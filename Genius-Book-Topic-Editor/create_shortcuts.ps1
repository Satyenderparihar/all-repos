$w = New-Object -ComObject WScript.Shell
$desktop = [Environment]::GetFolderPath('Desktop')

# 1. Genius Book Topic Editor
$s1 = $w.CreateShortcut("$desktop\Genius Book Topic Editor.lnk")
$s1.TargetPath = "D:\Antigravity - Agent\Genius_Book_Topic_Editor\Launch_Book_Topic_Editor.bat"
$s1.WorkingDirectory = "D:\Antigravity - Agent\Genius_Book_Topic_Editor"
$s1.Description = "Genius Trading Wallah - Book Topic Editor (100% Offline)"
$s1.IconLocation = "shell32.dll,70"
$s1.Save()

# 2. Auto Attach Infographics
$s2 = $w.CreateShortcut("$desktop\Auto Attach Infographics.lnk")
$s2.TargetPath = "D:\Antigravity - Agent\Genius_Book_Topic_Editor\Auto_Attach_Infographics.bat"
$s2.WorkingDirectory = "D:\Antigravity - Agent\Genius_Book_Topic_Editor"
$s2.Description = "Genius Trading Wallah - Auto Attach Infographics"
$s2.IconLocation = "shell32.dll,115"
$s2.Save()

# 3. Compress Book DOCX
$s3 = $w.CreateShortcut("$desktop\Compress Book DOCX.lnk")
$s3.TargetPath = "D:\Antigravity - Agent\Genius_Book_Topic_Editor\Compress_Docx.bat"
$s3.WorkingDirectory = "D:\Antigravity - Agent\Genius_Book_Topic_Editor"
$s3.Description = "Genius Trading Wallah - Compress Book DOCX (1GB to 100MB)"
$s3.IconLocation = "shell32.dll,165"
$s3.Save()

# 4. Word to PDF Converter
$pdfDir = (Get-Item "D:\Antigravity - Agent\*Free Word to PDF*").FullName
$s4 = $w.CreateShortcut("$desktop\Free Word to PDF Converter.lnk")
$s4.TargetPath = "$pdfDir\🚀 Start Converter.bat"
$s4.WorkingDirectory = $pdfDir
$s4.Description = "Free Word to PDF Converter"
$s4.IconLocation = "shell32.dll,100"
$s4.Save()

Write-Host "Desktop shortcuts created successfully!"
