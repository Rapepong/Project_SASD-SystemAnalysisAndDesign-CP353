using GameStore.Api.Domain.Rules;
using GameStore.Contracts;
using GameStore.DataAccess;
using GameStore.DataAccess.Models;
using Microsoft.EntityFrameworkCore;

namespace GameStore.Api.Domain.Services;

// Use Cases ของนักพัฒนาเกม (Developer):
//   สร้างเกมใหม่, แก้ไขเกม/ราคา/เปิด-ปิดการขาย, ใส่รูปปกเกม (เก็บใน PostgreSQL), ดูยอดขายเกมของตัวเอง
//
// กฎ:
//   - ต้องเป็นบัญชี role = Developer เท่านั้น (ไม่ใช่ -> 403)
//   - แก้ได้เฉพาะเกมที่ตัวเองเป็นเจ้าของ (games.developer_user_id) (ไม่ใช่ -> 404)
//   - ไม่มีการลบเกม เพราะมีประวัติการซื้อ/Game List อ้างอิงอยู่ ให้ "ซ่อนจากร้าน" (IsActive = false) แทน
//   - เปลี่ยนราคาแล้ว ไม่กระทบคำสั่งซื้อเก่า (order_items เก็บราคา ณ วันที่ซื้อไว้แล้ว)
public class DeveloperGameService
{
    public const decimal MaxPrice = 100_000m;

    private readonly GameStoreContext db;

    public DeveloperGameService(GameStoreContext db)
    {
        this.db = db;
    }

    public async Task<List<DeveloperGameDto>> GetMyGamesAsync(int developerId)
    {
        await db.EnsureDeveloperAsync(developerId);

        // OrderBy ต้องอยู่ก่อน Select (ToDto) เพราะ EF แปลงการเรียงตาม property ของ DTO เป็น SQL ไม่ได้
        var myGames = db.Games
            .Where(g => g.DeveloperUserId == developerId)
            .OrderBy(g => g.Title);

        return await ToDto(myGames).ToListAsync();
    }

    public async Task<DeveloperGameDto> GetMyGameAsync(int developerId, int gameId)
    {
        await db.EnsureDeveloperAsync(developerId);

        var game = await ToDto(db.Games.Where(g => g.Id == gameId && g.DeveloperUserId == developerId))
            .SingleOrDefaultAsync();

        return game ?? throw NotOwned(gameId);
    }

    public async Task<DeveloperGameDto> CreateGameAsync(int developerId, SaveGameRequest request)
    {
        string studioName = await db.EnsureDeveloperAsync(developerId);
        var (title, description) = Validate(request);
        var genres = await LoadGenresAsync(request.GenreIds);
        await EnsureTitleNotUsedAsync(developerId, title, exceptGameId: null);

        // ชื่อสตูดิโอที่แสดงในร้าน = ชื่อที่แสดงของบัญชีนักพัฒนา
        var game = new Game(title, studioName, description, request.Price, request.ReleaseDate, request.IsActive, developerId);
        foreach (var genre in genres)
            game.Genres.Add(genre);   // EF จะ INSERT ลง table กลาง game_genres ให้เอง

        db.Games.Add(game);
        await db.SaveChangesAsync();

        return await GetMyGameAsync(developerId, game.Id);
    }

    public async Task<DeveloperGameDto> UpdateGameAsync(int developerId, int gameId, SaveGameRequest request)
    {
        await db.EnsureDeveloperAsync(developerId);
        var (title, description) = Validate(request);
        var genres = await LoadGenresAsync(request.GenreIds);

        var game = await db.Games
            .Include(g => g.Genres)
            .SingleOrDefaultAsync(g => g.Id == gameId && g.DeveloperUserId == developerId)
            ?? throw NotOwned(gameId);

        await EnsureTitleNotUsedAsync(developerId, title, exceptGameId: gameId);

        game.Title = title;
        game.Description = description;
        game.Price = request.Price;
        game.ReleaseDate = request.ReleaseDate;
        game.IsActive = request.IsActive;

        // ปรับ genre ให้ตรงกับที่เลือกใหม่: ลบอันที่ไม่ได้เลือกแล้ว + เพิ่มอันที่เลือกเพิ่ม
        var newIds = genres.Select(g => g.Id).ToHashSet();
        foreach (var old in game.Genres.Where(g => !newIds.Contains(g.Id)).ToList())
            game.Genres.Remove(old);
        foreach (var genre in genres.Where(g => game.Genres.All(existing => existing.Id != g.Id)))
            game.Genres.Add(genre);

        await db.SaveChangesAsync();
        return await GetMyGameAsync(developerId, gameId);
    }

    // บันทึกรูปปกลง database (table game_images, column data เป็น bytea)
    // ถ้ามีรูปเดิมอยู่แล้วจะแทนที่ด้วยรูปใหม่
    public async Task UploadImageAsync(int developerId, int gameId, byte[] data)
    {
        await db.EnsureDeveloperAsync(developerId);
        string contentType = ImageRules.Validate(data);

        var game = await db.Games
            .Include(g => g.GameImage)
            .SingleOrDefaultAsync(g => g.Id == gameId && g.DeveloperUserId == developerId)
            ?? throw NotOwned(gameId);

        if (game.GameImage == null)
        {
            game.GameImage = new GameImage(contentType, data, DateTime.Now);
        }
        else
        {
            game.GameImage.ContentType = contentType;
            game.GameImage.Data = data;
            game.GameImage.UploadedAt = DateTime.Now;
        }

        await db.SaveChangesAsync();
    }

    public async Task DeleteImageAsync(int developerId, int gameId)
    {
        await db.EnsureDeveloperAsync(developerId);

        var image = await db.GameImages
            .SingleOrDefaultAsync(i => i.GameId == gameId && i.Game.DeveloperUserId == developerId)
            ?? throw DomainException.NotFound("เกมนี้ไม่มีรูปปก หรือไม่ใช่เกมของคุณ");

        db.GameImages.Remove(image);
        await db.SaveChangesAsync();
    }

    // ---------------------------------------------------------------

    private static (string Title, string Description) Validate(SaveGameRequest request)
    {
        string title = (request.Title ?? "").Trim();
        string description = (request.Description ?? "").Trim();

        if (title.Length is 0 or > 150)
            throw DomainException.Validation("กรุณากรอกชื่อเกม (ไม่เกิน 150 ตัวอักษร)");
        if (description.Length > 2000)
            throw DomainException.Validation("คำอธิบายเกมต้องไม่เกิน 2,000 ตัวอักษร");
        if (request.Price <= 0 || request.Price > MaxPrice)
            throw DomainException.Validation($"ราคาต้องมากกว่า 0 และไม่เกิน {MaxPrice:#,0} บาท");
        if (decimal.Round(request.Price, 2) != request.Price)
            throw DomainException.Validation("ราคามีทศนิยมได้ไม่เกิน 2 ตำแหน่ง");
        if (request.ReleaseDate.Year < 1970)
            throw DomainException.Validation("วันวางจำหน่ายไม่ถูกต้อง");

        return (title, description);
    }

    private async Task<List<Genre>> LoadGenresAsync(List<int>? genreIds)
    {
        var ids = (genreIds ?? []).Distinct().ToList();
        if (ids.Count == 0)
            throw DomainException.Validation("กรุณาเลือกแนวเกมอย่างน้อย 1 แนว");

        var genres = await db.Genres.Where(g => ids.Contains(g.Id)).ToListAsync();
        if (genres.Count != ids.Count)
            throw DomainException.Validation("มีแนวเกม (genre) ที่ไม่มีอยู่ในระบบ");

        return genres;
    }

    private async Task EnsureTitleNotUsedAsync(int developerId, string title, int? exceptGameId)
    {
        string lower = title.ToLower();
        bool used = await db.Games.AnyAsync(g =>
            g.DeveloperUserId == developerId && g.Title.ToLower() == lower && g.Id != exceptGameId);
        if (used)
            throw DomainException.Conflict($"คุณมีเกมชื่อ '{title}' อยู่แล้ว");
    }

    private static DomainException NotOwned(int gameId) =>
        DomainException.NotFound($"ไม่พบเกม id {gameId} ในรายการเกมของคุณ");

    // แปลง Game (entity) เป็น DTO ภายใน query เดียว (ไม่ดึงข้อมูลรูป bytea มาด้วย)
    private static IQueryable<DeveloperGameDto> ToDto(IQueryable<Game> games) =>
        games.Select(g => new DeveloperGameDto(
            g.Id,
            g.Title,
            g.Developer,
            g.Description,
            g.Price,
            g.ReleaseDate,
            g.IsActive,
            g.Genres.OrderBy(x => x.Name).Select(x => x.Id).ToList(),
            g.Genres.OrderBy(x => x.Name).Select(x => x.Name).ToList(),
            g.GameImage != null ? g.GameImage.UploadedAt : null,
            g.OrderItems.Count(i => !i.IsRefunded),
            g.OrderItems.Where(i => !i.IsRefunded).Sum(i => i.Price)));
}
