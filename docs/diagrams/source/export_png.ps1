# แปลงไฟล์ SVG ใน docs/diagrams เป็น PNG (ความละเอียด 2 เท่า) ด้วย Microsoft Edge แบบ headless
# วิธีใช้ (PowerShell ที่ root ของโปรเจกต์):
#   python docs/diagrams/source/generate_diagrams.py docs/diagrams
#   powershell -ExecutionPolicy Bypass -File docs/diagrams/source/export_png.ps1

# Edge เขียนข้อความ "bytes written" ออกทาง stderr จึงไม่ใช้ ErrorActionPreference = Stop
$ErrorActionPreference = "Continue"
$diagrams = Resolve-Path (Join-Path $PSScriptRoot "..")
$png = Join-Path $diagrams "png"
New-Item -ItemType Directory -Force $png | Out-Null

$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
if (-not (Test-Path $edge)) { $edge = "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe" }
$profileDir = Join-Path $env:TEMP "gamestore-edge-profile"

Get-ChildItem $diagrams -Filter *.svg | ForEach-Object {
    # อ่านขนาดภาพจาก attribute width/height ของ SVG
    $head = Get-Content $_.FullName -TotalCount 1 -Encoding UTF8
    $w = [regex]::Match($head, 'width="(\d+)"').Groups[1].Value
    $h = [regex]::Match($head, 'height="(\d+)"').Groups[1].Value
    $out = Join-Path $png ($_.BaseName + ".png")
    $url = "file:///" + ($_.FullName -replace '\\', '/')
    & $edge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 `
        "--user-data-dir=$profileDir" "--window-size=$w,$h" "--screenshot=$out" $url 2>&1 | Out-Null
    Write-Host "png: $out"
}
