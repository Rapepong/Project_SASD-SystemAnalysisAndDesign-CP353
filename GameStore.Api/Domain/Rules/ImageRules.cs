namespace GameStore.Api.Domain.Rules;

// กฎของรูปปกเกมที่ upload เข้ามา
//   1. ขนาดไม่เกิน 2 MB (database ก็มี CHECK constraint ซ้ำอีกชั้น)
//   2. ต้องเป็น PNG หรือ JPEG เท่านั้น
//
// ตรวจชนิดไฟล์จาก "magic bytes" (ไบต์แรก ๆ ของไฟล์) ไม่เชื่อนามสกุลหรือ Content-Type ที่ client ส่งมา
// เพราะ client จะส่งอะไรมาก็ได้ เช่น เปลี่ยนชื่อไฟล์ .exe เป็น .png
public static class ImageRules
{
    public const int MaxBytes = 2 * 1024 * 1024;

    private static readonly byte[] PngSignature = [0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A];
    private static readonly byte[] JpegSignature = [0xFF, 0xD8, 0xFF];

    // คืนค่า content type ("image/png" / "image/jpeg") หรือ null ถ้าไม่ใช่รูปที่รองรับ
    public static string? DetectContentType(byte[] data)
    {
        if (data.AsSpan().StartsWith(PngSignature)) return "image/png";
        if (data.AsSpan().StartsWith(JpegSignature)) return "image/jpeg";
        return null;
    }

    // ตรวจรูป ถ้าผิดกฎจะ throw DomainException (400) ถ้าผ่านจะคืน content type
    public static string Validate(byte[] data)
    {
        if (data.Length == 0)
            throw DomainException.Validation("ไม่พบไฟล์รูป");
        if (data.Length > MaxBytes)
            throw DomainException.Validation($"รูปมีขนาด {data.Length / 1024.0 / 1024.0:0.##} MB เกินกำหนด (ไม่เกิน 2 MB)");

        return DetectContentType(data)
            ?? throw DomainException.Validation("รองรับเฉพาะไฟล์รูป PNG หรือ JPEG เท่านั้น");
    }
}
