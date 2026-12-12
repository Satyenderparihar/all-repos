$WshShell = New-Object -ComObject WScript.Shell
$DesktopPath = [System.Environment]::GetFolderPath('Desktop')
$ShortcutPath = Join-Path $DesktopPath "Satyanarayan Studio Automation.lnk"
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = "cmd.exe"
$Shortcut.Arguments = '/c cd /d "D:\Antigravity - Agent\📁 🎬 Satyanarayan-Studio-Automation" && "⚡ Start Satyanarayan Studio Automation.bat"'
$Shortcut.WorkingDirectory = "D:\Antigravity - Agent\📁 🎬 Satyanarayan-Studio-Automation"
$Shortcut.Description = "Satyanarayan Studio Automation - Master Production Engine"
$Shortcut.Save()
Write-Output "Shortcut created at: $ShortcutPath"

