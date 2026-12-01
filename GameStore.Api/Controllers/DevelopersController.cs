using GameStore.Api.Domain.Services;
using GameStore.Contracts;
using Microsoft.AspNetCore.Mvc;

namespace GameStore.Api.Controllers;

// เกมที่นักพัฒนา (Developer) เป็นเจ้าของ  ->  /developers/{developerId}/games
// developerId คือ user id ของบัญชีที่มี role = Developer
[ApiController]
[Route("api/v1/")]
public class DevelopersController : ControllerBase
{
    private readonly DeveloperGameService developerGames;

    public DevelopersController(DeveloperGameService developerGames)
    {
        this.developerGames = developerGames;
    }

    // GET /api/v1/developers/3/games        เกมทั้งหมดของนักพัฒนา (รวมที่ซ่อนไว้) + ยอดขาย
    [HttpGet("developers/{developerId:int}/games")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status403Forbidden)]
    public async Task<List<DeveloperGameDto>> GetMyGames(int developerId)
    {
        return await developerGames.GetMyGamesAsync(developerId);
    }

    // GET /api/v1/developers/3/games/18
    [HttpGet("developers/{developerId:int}/games/{gameId:int}")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public async Task<DeveloperGameDto> GetMyGame(int developerId, int gameId)
    {
        return await developerGames.GetMyGameAsync(developerId, gameId);
    }

    // POST /api/v1/developers/3/games       สร้างเกมใหม่ -> 201 Created
    [HttpPost("developers/{developerId:int}/games")]
    [ProducesResponseType(StatusCodes.Status201Created)]
    [ProducesResponseType(StatusCodes.Status400BadRequest)]
    [ProducesResponseType(StatusCodes.Status403Forbidden)]
    [ProducesResponseType(StatusCodes.Status409Conflict)]
    public async Task<ActionResult<DeveloperGameDto>> CreateGame(int developerId, SaveGameRequest request)
    {
        DeveloperGameDto game = await developerGames.CreateGameAsync(developerId, request);
        return CreatedAtAction(nameof(GetMyGame), new { developerId, gameId = game.Id }, game);
    }

    // PUT /api/v1/developers/3/games/18     แก้ไขเกมทั้งก้อน (ชื่อ ราคา genre เปิด/ปิดการขาย)
    [HttpPut("developers/{developerId:int}/games/{gameId:int}")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status400BadRequest)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public async Task<DeveloperGameDto> UpdateGame(int developerId, int gameId, SaveGameRequest request)
    {
        return await developerGames.UpdateGameAsync(developerId, gameId, request);
    }

    // PUT /api/v1/developers/3/games/18/image   upload รูปปก (multipart/form-data, field ชื่อ "file") -> 204
    // รูปจะถูกเก็บลง PostgreSQL (table game_images, type bytea)
    // RequestSizeLimit: ถ้า body ใหญ่เกิน 5 MB server จะตัดทิ้งทันที (413) ไม่ต้องอ่านทั้งก้อน
    [HttpPut("developers/{developerId:int}/games/{gameId:int}/image")]
    [Consumes("multipart/form-data")]
    [RequestSizeLimit(5 * 1024 * 1024)]
    [ProducesResponseType(StatusCodes.Status204NoContent)]
    [ProducesResponseType(StatusCodes.Status400BadRequest)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public async Task<IActionResult> UploadImage(int developerId, int gameId, IFormFile file)
    {
        using var buffer = new MemoryStream();
        await file.CopyToAsync(buffer);
        await developerGames.UploadImageAsync(developerId, gameId, buffer.ToArray());
        return NoContent();
    }

    // DELETE /api/v1/developers/3/games/18/image   ลบรูปปก -> 204
    [HttpDelete("developers/{developerId:int}/games/{gameId:int}/image")]
    [ProducesResponseType(StatusCodes.Status204NoContent)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public async Task<IActionResult> DeleteImage(int developerId, int gameId)
    {
        await developerGames.DeleteImageAsync(developerId, gameId);
        return NoContent();
    }
}
