using GameStore.Client.Services;

namespace GameStore.Client.UI;

// เก็บรูปปกเกมที่โหลดจาก server ไว้ในหน่วยความจำ จะได้ไม่ต้องโหลดซ้ำทุกครั้งที่เปิดหน้าร้าน
// key = gameId + เวลาที่ upload รูป -> ถ้านักพัฒนาเปลี่ยนรูป เวลาจะเปลี่ยน แล้วจะโหลดรูปใหม่เอง
public static class GameImageCache
{
    private static readonly Dictionary<string, Image> cache = [];

    // คืนรูป หรือ null ถ้าเกมไม่มีรูป / โหลดไม่สำเร็จ (ผู้เรียกจะวาดปกขึ้นมาเองแทน)
    public static async Task<Image?> GetAsync(int gameId, DateTime? imageUpdatedAt)
    {
        if (imageUpdatedAt == null)
            return null;

        string key = $"{gameId}:{imageUpdatedAt.Value.Ticks}";
        if (cache.TryGetValue(key, out var cached))
            return cached;

        try
        {
            byte[] data = await StoreApi.GetGameImageAsync(gameId);
            Image image = FromBytes(data);
            cache[key] = image;
            return image;
        }
        catch (Exception ex) when (ex is ApiException or ArgumentException)
        {
            return null;   // รูปเสีย หรือ server ไม่ตอบ -> ใช้ปกที่วาดเองแทน
        }
    }

    // แปลง byte[] เป็น Image โดย copy ออกมาเป็น Bitmap ใหม่
    // (Image.FromStream ต้องการให้ stream เปิดค้างไว้ตลอดอายุของรูป จึง copy ออกมาก่อนปิด stream)
    public static Image FromBytes(byte[] data)
    {
        using var stream = new MemoryStream(data);
        using var original = Image.FromStream(stream);
        return new Bitmap(original);
    }
}
