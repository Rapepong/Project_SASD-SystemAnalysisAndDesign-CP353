using GameStore.Api.Domain;
using GameStore.Api.Domain.Rules;

namespace GameStore.Tests;

// ทดสอบกฎของรูปปกเกม: ต้องเป็น PNG/JPEG จริง (ดูจาก magic bytes) และไม่เกิน 2 MB
public class ImageRulesTests
{
    private static readonly byte[] PngHeader = [0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A];
    private static readonly byte[] JpegHeader = [0xFF, 0xD8, 0xFF, 0xE0];

    private static byte[] FileOf(byte[] header, int totalBytes)
    {
        var data = new byte[totalBytes];
        header.CopyTo(data, 0);
        return data;
    }

    [Fact]
    public void Png_IsDetected()
    {
        Assert.Equal("image/png", ImageRules.Validate(FileOf(PngHeader, 1000)));
    }

    [Fact]
    public void Jpeg_IsDetected()
    {
        Assert.Equal("image/jpeg", ImageRules.Validate(FileOf(JpegHeader, 1000)));
    }

    [Fact]
    public void TextFileRenamedToPng_IsRejected()
    {
        byte[] text = "this is not an image"u8.ToArray();

        var ex = Assert.Throws<DomainException>(() => ImageRules.Validate(text));
        Assert.Equal(DomainErrorKind.Validation, ex.Kind);
    }

    [Fact]
    public void ExactlyTwoMegabytes_IsAccepted()
    {
        Assert.Equal("image/png", ImageRules.Validate(FileOf(PngHeader, ImageRules.MaxBytes)));
    }

    [Fact]
    public void OverTwoMegabytes_IsRejected()
    {
        var ex = Assert.Throws<DomainException>(() => ImageRules.Validate(FileOf(PngHeader, ImageRules.MaxBytes + 1)));
        Assert.Contains("2 MB", ex.Message);
    }

    [Fact]
    public void EmptyFile_IsRejected()
    {
        Assert.Throws<DomainException>(() => ImageRules.Validate([]));
    }
}
