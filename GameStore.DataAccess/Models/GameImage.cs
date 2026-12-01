using System;
using System.Collections.Generic;
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;
using Microsoft.EntityFrameworkCore;

namespace GameStore.DataAccess.Models;

[Table("game_images")]
public partial class GameImage
{
    [Key]
    [Column("game_id")]
    public int GameId { get; set; }

    [Column("content_type")]
    [StringLength(50)]
    public string ContentType { get; set; } = null!;

    [Column("data")]
    public byte[] Data { get; set; } = null!;

    [Column("uploaded_at", TypeName = "timestamp without time zone")]
    public DateTime UploadedAt { get; set; }

    [ForeignKey("GameId")]
    [InverseProperty("GameImage")]
    public virtual Game Game { get; set; } = null!;
}
