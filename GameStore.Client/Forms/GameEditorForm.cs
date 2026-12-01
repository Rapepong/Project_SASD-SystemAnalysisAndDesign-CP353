using GameStore.Client.Services;
using GameStore.Client.UI;
using GameStore.Contracts;

namespace GameStore.Client.Forms
{
    // หน้าสร้าง/แก้ไขเกม สำหรับนักพัฒนาเกม (Developer)
    //   1. กรอกชื่อเกม ราคา วันวางจำหน่าย แนวเกม คำอธิบาย
    //   2. เลือกรูปปก (PNG/JPG) -> กดบันทึก แล้วรูปจะถูกส่งไปเก็บใน PostgreSQL
    public partial class GameEditorForm : Form
    {
        private const int MaxImageBytes = 2 * 1024 * 1024;   // ต้องตรงกับ ImageRules.MaxBytes ฝั่ง server

        private readonly DeveloperGameDto? existing;

        // รูปที่เลือกใหม่ แต่ยังไม่ได้ upload (จะ upload ตอนกดบันทึก)
        private byte[]? newImageBytes;
        private string? newImageFileName;
        private string? newImageContentType;
        private bool removeImage;

        // เกมหลังบันทึกสำเร็จ (ใช้ต่อได้ ถ้าบันทึกข้อมูลเกมผ่านแต่ upload รูปไม่ผ่าน แล้วกดบันทึกซ้ำ)
        public DeveloperGameDto? SavedGame { get; private set; }

        private sealed record GenreItem(GenreDto Genre)
        {
            public override string ToString() => Genre.Name;
        }

        public GameEditorForm(List<GenreDto> genres, DeveloperGameDto? existing)
        {
            InitializeComponent();
            this.existing = existing;
            SavedGame = existing;

            foreach (var genre in genres)
                clbGenres.Items.Add(new GenreItem(genre), existing?.GenreIds.Contains(genre.Id) == true);

            if (existing == null)
            {
                lblHeader.Text = "สร้างเกมใหม่";
                dtpRelease.Value = DateTime.Today;
            }
            else
            {
                lblHeader.Text = "แก้ไขเกม";
                txtTitle.Text = existing.Title;
                numPrice.Value = Math.Clamp(existing.Price, numPrice.Minimum, numPrice.Maximum);
                dtpRelease.Value = existing.ReleaseDate.ToDateTime(TimeOnly.MinValue);
                txtDescription.Text = existing.Description;
                chkActive.Checked = existing.IsActive;
            }
            UpdateCoverInfo();
        }

        private async void GameEditorForm_Load(object sender, EventArgs e)
        {
            // แสดงรูปปกเดิม (ถ้ามี)
            if (existing?.ImageUpdatedAt != null)
            {
                picCover.Image = await GameImageCache.GetAsync(existing.Id, existing.ImageUpdatedAt);
                UpdateCoverInfo();
            }
        }

        private void btnChooseImage_Click(object sender, EventArgs e)
        {
            using var dialog = new OpenFileDialog
            {
                Title = "เลือกรูปปกเกม",
                Filter = "รูปภาพ PNG / JPEG (*.png;*.jpg;*.jpeg)|*.png;*.jpg;*.jpeg",
            };
            if (dialog.ShowDialog(this) != DialogResult.OK)
                return;

            var file = new FileInfo(dialog.FileName);
            if (file.Length > MaxImageBytes)
            {
                MessageBox.Show(this, $"รูปมีขนาด {file.Length / 1024.0 / 1024.0:0.##} MB\nกรุณาเลือกรูปที่ไม่เกิน 2 MB",
                    "รูปใหญ่เกินไป", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            byte[] bytes = File.ReadAllBytes(file.FullName);
            Image preview;
            try
            {
                preview = GameImageCache.FromBytes(bytes);
            }
            catch (ArgumentException)
            {
                MessageBox.Show(this, "ไฟล์นี้ไม่ใช่รูปภาพที่เปิดได้", "ไฟล์ไม่ถูกต้อง",
                    MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            newImageBytes = bytes;
            newImageFileName = file.Name;
            newImageContentType = file.Extension.Equals(".png", StringComparison.OrdinalIgnoreCase) ? "image/png" : "image/jpeg";
            removeImage = false;
            picCover.Image = preview;
            UpdateCoverInfo();
        }

        private void btnRemoveImage_Click(object sender, EventArgs e)
        {
            newImageBytes = null;
            removeImage = true;
            picCover.Image = null;
            UpdateCoverInfo();
        }

        private void UpdateCoverInfo()
        {
            if (newImageBytes != null)
                lblCoverInfo.Text = $"รูปใหม่: {newImageFileName} ({newImageBytes.Length / 1024.0:0} KB)\nจะถูกบันทึกลง database เมื่อกด \"บันทึก\"";
            else if (removeImage)
                lblCoverInfo.Text = "รูปปกจะถูกลบเมื่อกด \"บันทึก\" (ร้านจะวาดปกให้แทน)";
            else if (picCover.Image != null)
                lblCoverInfo.Text = "รูปปกปัจจุบัน (เก็บอยู่ใน PostgreSQL)";
            else
                lblCoverInfo.Text = "ยังไม่มีรูปปก (ร้านจะวาดปกจากชื่อเกมและแนวเกมให้)";

            btnRemoveImage.Enabled = picCover.Image != null;
        }

        private async void btnSave_Click(object sender, EventArgs e)
        {
            var genreIds = clbGenres.CheckedItems.Cast<GenreItem>().Select(item => item.Genre.Id).ToList();
            if (string.IsNullOrWhiteSpace(txtTitle.Text))
            {
                MessageBox.Show(this, "กรุณากรอกชื่อเกม", "ข้อมูลไม่ครบ", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }
            if (genreIds.Count == 0)
            {
                MessageBox.Show(this, "กรุณาเลือกแนวเกมอย่างน้อย 1 แนว", "ข้อมูลไม่ครบ", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            var request = new SaveGameRequest(
                txtTitle.Text,
                txtDescription.Text,
                numPrice.Value,
                DateOnly.FromDateTime(dtpRelease.Value),
                chkActive.Checked,
                genreIds);
            int developerId = Session.UserId;

            btnSave.Enabled = false;
            bool ok = await Ui.RunAsync(this, async () =>
            {
                // 1) บันทึกข้อมูลเกม (สร้างใหม่ หรือ แก้ไข)
                DeveloperGameDto saved = SavedGame == null
                    ? await StoreApi.CreateGameAsync(developerId, request)
                    : await StoreApi.UpdateGameAsync(developerId, SavedGame.Id, request);
                SavedGame = saved;
                lblHeader.Text = "แก้ไขเกม";

                // 2) บันทึกรูปปกลง database (แยก request เพราะส่งเป็นไฟล์ ไม่ใช่ JSON)
                if (newImageBytes != null)
                {
                    await StoreApi.UploadGameImageAsync(developerId, saved.Id, newImageBytes, newImageFileName!, newImageContentType!);
                    newImageBytes = null;
                }
                else if (removeImage && saved.ImageUpdatedAt != null)
                {
                    await StoreApi.DeleteGameImageAsync(developerId, saved.Id);
                }
                removeImage = false;
            });
            btnSave.Enabled = true;
            UpdateCoverInfo();

            if (!ok)
                return;   // แสดง error แล้ว ผู้ใช้แก้ไขแล้วกดบันทึกซ้ำได้

            Ui.Info(this, $"บันทึกเกม '{SavedGame!.Title}' เรียบร้อย");
            DialogResult = DialogResult.OK;
            Close();
        }
    }
}
