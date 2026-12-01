using GameStore.DataAccess;
using Microsoft.EntityFrameworkCore;

namespace GameStore.Api.Domain.Services;

// การตรวจสอบที่หลาย service ใช้ร่วมกัน
public static class DbChecks
{
    public static async Task EnsureUserExistsAsync(this GameStoreContext db, int userId)
    {
        bool exists = await db.Users.AnyAsync(u => u.Id == userId);
        if (!exists)
            throw DomainException.NotFound($"ไม่พบผู้ใช้ id {userId}");
    }

    // ตรวจว่าเป็นบัญชีนักพัฒนาเกม (role = Developer) และคืนชื่อที่แสดง (ใช้เป็นชื่อสตูดิโอ)
    public static async Task<string> EnsureDeveloperAsync(this GameStoreContext db, int userId)
    {
        var user = await db.Users
            .Where(u => u.Id == userId)
            .Select(u => new { u.Role, u.DisplayName })
            .SingleOrDefaultAsync()
            ?? throw DomainException.NotFound($"ไม่พบผู้ใช้ id {userId}");

        if (user.Role != (int)Contracts.UserRole.Developer)
            throw DomainException.Forbidden("เฉพาะบัญชีนักพัฒนาเกม (Developer) เท่านั้นที่จัดการเกมได้");

        return user.DisplayName;
    }
}
