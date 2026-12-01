namespace GameStore.Client.Forms
{
    partial class GameEditorForm
    {
        /// <summary>
        ///  Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        ///  Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        ///  Required method for Designer support - do not modify
        ///  the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            lblHeader = new Label();
            lblName = new Label();
            txtTitle = new TextBox();
            lblPrice = new Label();
            numPrice = new NumericUpDown();
            lblRelease = new Label();
            dtpRelease = new DateTimePicker();
            lblGenres = new Label();
            clbGenres = new CheckedListBox();
            lblDescription = new Label();
            txtDescription = new TextBox();
            chkActive = new CheckBox();
            lblCover = new Label();
            picCover = new PictureBox();
            lblCoverInfo = new Label();
            btnChooseImage = new Button();
            btnRemoveImage = new Button();
            btnSave = new Button();
            btnCancel = new Button();
            ((System.ComponentModel.ISupportInitialize)numPrice).BeginInit();
            ((System.ComponentModel.ISupportInitialize)picCover).BeginInit();
            SuspendLayout();
            //
            // lblHeader
            //
            lblHeader.AutoSize = true;
            lblHeader.Font = new Font("Leelawadee UI", 16F, FontStyle.Bold);
            lblHeader.ForeColor = Color.White;
            lblHeader.Location = new Point(20, 16);
            lblHeader.Name = "lblHeader";
            lblHeader.Size = new Size(140, 30);
            lblHeader.TabIndex = 0;
            lblHeader.Text = "สร้างเกมใหม่";
            //
            // lblName
            //
            lblName.AutoSize = true;
            lblName.Location = new Point(24, 64);
            lblName.Name = "lblName";
            lblName.Size = new Size(50, 19);
            lblName.TabIndex = 1;
            lblName.Text = "ชื่อเกม";
            //
            // txtTitle
            //
            txtTitle.BackColor = Color.FromArgb(50, 61, 76);
            txtTitle.BorderStyle = BorderStyle.FixedSingle;
            txtTitle.ForeColor = Color.White;
            txtTitle.Location = new Point(24, 88);
            txtTitle.MaxLength = 150;
            txtTitle.Name = "txtTitle";
            txtTitle.Size = new Size(400, 25);
            txtTitle.TabIndex = 2;
            //
            // lblPrice
            //
            lblPrice.AutoSize = true;
            lblPrice.Location = new Point(24, 130);
            lblPrice.Name = "lblPrice";
            lblPrice.Size = new Size(77, 19);
            lblPrice.TabIndex = 3;
            lblPrice.Text = "ราคา (บาท)";
            //
            // numPrice
            //
            numPrice.BackColor = Color.FromArgb(50, 61, 76);
            numPrice.DecimalPlaces = 2;
            numPrice.ForeColor = Color.White;
            numPrice.Location = new Point(24, 154);
            numPrice.Maximum = new decimal(new int[] { 100000, 0, 0, 0 });
            numPrice.Minimum = new decimal(new int[] { 1, 0, 0, 0 });
            numPrice.Name = "numPrice";
            numPrice.Size = new Size(190, 25);
            numPrice.TabIndex = 4;
            numPrice.ThousandsSeparator = true;
            numPrice.Value = new decimal(new int[] { 199, 0, 0, 0 });
            //
            // lblRelease
            //
            lblRelease.AutoSize = true;
            lblRelease.Location = new Point(234, 130);
            lblRelease.Name = "lblRelease";
            lblRelease.Size = new Size(96, 19);
            lblRelease.TabIndex = 5;
            lblRelease.Text = "วันวางจำหน่าย";
            //
            // dtpRelease
            //
            dtpRelease.CustomFormat = "dd/MM/yyyy";
            dtpRelease.Format = DateTimePickerFormat.Custom;
            dtpRelease.Location = new Point(234, 154);
            dtpRelease.Name = "dtpRelease";
            dtpRelease.Size = new Size(190, 25);
            dtpRelease.TabIndex = 6;
            //
            // lblGenres
            //
            lblGenres.AutoSize = true;
            lblGenres.Location = new Point(24, 196);
            lblGenres.Name = "lblGenres";
            lblGenres.Size = new Size(185, 19);
            lblGenres.TabIndex = 7;
            lblGenres.Text = "แนวเกม (เลือกได้หลายแนว)";
            //
            // clbGenres
            //
            clbGenres.BackColor = Color.FromArgb(22, 32, 45);
            clbGenres.BorderStyle = BorderStyle.None;
            clbGenres.CheckOnClick = true;
            clbGenres.ColumnWidth = 130;
            clbGenres.ForeColor = Color.FromArgb(199, 213, 224);
            clbGenres.FormattingEnabled = true;
            clbGenres.Location = new Point(24, 220);
            clbGenres.MultiColumn = true;
            clbGenres.Name = "clbGenres";
            clbGenres.Size = new Size(400, 110);
            clbGenres.TabIndex = 8;
            //
            // lblDescription
            //
            lblDescription.AutoSize = true;
            lblDescription.Location = new Point(24, 344);
            lblDescription.Name = "lblDescription";
            lblDescription.Size = new Size(70, 19);
            lblDescription.TabIndex = 9;
            lblDescription.Text = "คำอธิบาย";
            //
            // txtDescription
            //
            txtDescription.BackColor = Color.FromArgb(50, 61, 76);
            txtDescription.BorderStyle = BorderStyle.FixedSingle;
            txtDescription.ForeColor = Color.White;
            txtDescription.Location = new Point(24, 368);
            txtDescription.MaxLength = 2000;
            txtDescription.Multiline = true;
            txtDescription.Name = "txtDescription";
            txtDescription.ScrollBars = ScrollBars.Vertical;
            txtDescription.Size = new Size(400, 110);
            txtDescription.TabIndex = 10;
            //
            // chkActive
            //
            chkActive.AutoSize = true;
            chkActive.Checked = true;
            chkActive.CheckState = CheckState.Checked;
            chkActive.ForeColor = Color.FromArgb(210, 239, 169);
            chkActive.Location = new Point(24, 494);
            chkActive.Name = "chkActive";
            chkActive.Size = new Size(260, 23);
            chkActive.TabIndex = 11;
            chkActive.Text = "วางขายในร้าน (ลูกค้ามองเห็นและซื้อได้)";
            chkActive.UseVisualStyleBackColor = true;
            //
            // lblCover
            //
            lblCover.AutoSize = true;
            lblCover.Location = new Point(456, 64);
            lblCover.Name = "lblCover";
            lblCover.Size = new Size(229, 19);
            lblCover.TabIndex = 12;
            lblCover.Text = "รูปปกเกม (PNG / JPG ไม่เกิน 2 MB)";
            //
            // picCover
            //
            picCover.BackColor = Color.FromArgb(22, 32, 45);
            picCover.Location = new Point(456, 88);
            picCover.Name = "picCover";
            picCover.Size = new Size(280, 158);
            picCover.SizeMode = PictureBoxSizeMode.Zoom;
            picCover.TabIndex = 13;
            picCover.TabStop = false;
            //
            // lblCoverInfo
            //
            lblCoverInfo.Font = new Font("Leelawadee UI", 9F);
            lblCoverInfo.ForeColor = Color.FromArgb(143, 152, 160);
            lblCoverInfo.Location = new Point(456, 252);
            lblCoverInfo.Name = "lblCoverInfo";
            lblCoverInfo.Size = new Size(280, 44);
            lblCoverInfo.TabIndex = 14;
            lblCoverInfo.Text = "ยังไม่มีรูป";
            //
            // btnChooseImage
            //
            btnChooseImage.BackColor = Color.FromArgb(42, 71, 94);
            btnChooseImage.Cursor = Cursors.Hand;
            btnChooseImage.FlatAppearance.BorderSize = 0;
            btnChooseImage.FlatStyle = FlatStyle.Flat;
            btnChooseImage.ForeColor = Color.FromArgb(102, 192, 244);
            btnChooseImage.Location = new Point(456, 302);
            btnChooseImage.Name = "btnChooseImage";
            btnChooseImage.Size = new Size(160, 36);
            btnChooseImage.TabIndex = 15;
            btnChooseImage.Text = "เลือกรูปปก...";
            btnChooseImage.UseVisualStyleBackColor = false;
            btnChooseImage.Click += btnChooseImage_Click;
            //
            // btnRemoveImage
            //
            btnRemoveImage.BackColor = Color.FromArgb(61, 79, 97);
            btnRemoveImage.Cursor = Cursors.Hand;
            btnRemoveImage.FlatAppearance.BorderSize = 0;
            btnRemoveImage.FlatStyle = FlatStyle.Flat;
            btnRemoveImage.ForeColor = Color.White;
            btnRemoveImage.Location = new Point(624, 302);
            btnRemoveImage.Name = "btnRemoveImage";
            btnRemoveImage.Size = new Size(112, 36);
            btnRemoveImage.TabIndex = 16;
            btnRemoveImage.Text = "ลบรูป";
            btnRemoveImage.UseVisualStyleBackColor = false;
            btnRemoveImage.Click += btnRemoveImage_Click;
            //
            // btnSave
            //
            btnSave.BackColor = Color.FromArgb(92, 126, 16);
            btnSave.Cursor = Cursors.Hand;
            btnSave.FlatAppearance.BorderSize = 0;
            btnSave.FlatStyle = FlatStyle.Flat;
            btnSave.Font = new Font("Leelawadee UI", 10F, FontStyle.Bold);
            btnSave.ForeColor = Color.FromArgb(210, 239, 169);
            btnSave.Location = new Point(456, 484);
            btnSave.Name = "btnSave";
            btnSave.Size = new Size(170, 44);
            btnSave.TabIndex = 17;
            btnSave.Text = "บันทึก";
            btnSave.UseVisualStyleBackColor = false;
            btnSave.Click += btnSave_Click;
            //
            // btnCancel
            //
            btnCancel.BackColor = Color.FromArgb(61, 79, 97);
            btnCancel.Cursor = Cursors.Hand;
            btnCancel.DialogResult = DialogResult.Cancel;
            btnCancel.FlatAppearance.BorderSize = 0;
            btnCancel.FlatStyle = FlatStyle.Flat;
            btnCancel.ForeColor = Color.White;
            btnCancel.Location = new Point(636, 484);
            btnCancel.Name = "btnCancel";
            btnCancel.Size = new Size(100, 44);
            btnCancel.TabIndex = 18;
            btnCancel.Text = "ปิด";
            btnCancel.UseVisualStyleBackColor = false;
            //
            // GameEditorForm
            //
            AutoScaleDimensions = new SizeF(7F, 17F);
            AutoScaleMode = AutoScaleMode.Font;
            BackColor = Color.FromArgb(27, 40, 56);
            CancelButton = btnCancel;
            ClientSize = new Size(760, 548);
            Controls.Add(lblHeader);
            Controls.Add(lblName);
            Controls.Add(txtTitle);
            Controls.Add(lblPrice);
            Controls.Add(numPrice);
            Controls.Add(lblRelease);
            Controls.Add(dtpRelease);
            Controls.Add(lblGenres);
            Controls.Add(clbGenres);
            Controls.Add(lblDescription);
            Controls.Add(txtDescription);
            Controls.Add(chkActive);
            Controls.Add(lblCover);
            Controls.Add(picCover);
            Controls.Add(lblCoverInfo);
            Controls.Add(btnChooseImage);
            Controls.Add(btnRemoveImage);
            Controls.Add(btnSave);
            Controls.Add(btnCancel);
            Font = new Font("Leelawadee UI", 10F);
            ForeColor = Color.FromArgb(199, 213, 224);
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            MinimizeBox = false;
            Name = "GameEditorForm";
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            Text = "จัดการเกม";
            Load += GameEditorForm_Load;
            ((System.ComponentModel.ISupportInitialize)numPrice).EndInit();
            ((System.ComponentModel.ISupportInitialize)picCover).EndInit();
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Label lblHeader;
        private Label lblName;
        private TextBox txtTitle;
        private Label lblPrice;
        private NumericUpDown numPrice;
        private Label lblRelease;
        private DateTimePicker dtpRelease;
        private Label lblGenres;
        private CheckedListBox clbGenres;
        private Label lblDescription;
        private TextBox txtDescription;
        private CheckBox chkActive;
        private Label lblCover;
        private PictureBox picCover;
        private Label lblCoverInfo;
        private Button btnChooseImage;
        private Button btnRemoveImage;
        private Button btnSave;
        private Button btnCancel;
    }
}
