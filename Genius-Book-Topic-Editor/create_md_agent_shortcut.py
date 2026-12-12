import os
import sys

def create_desktop_shortcut():
    import win32com.client
    shell = win32com.client.Dispatch("WScript.Shell")
    desktop = shell.SpecialFolders("Desktop")
    shortcut_path = os.path.join(desktop, "Auto Sync MD to GitHub.lnk")
    
    shortcut = shell.CreateShortcut(shortcut_path)
    shortcut.TargetPath = r"D:\Antigravity - Agent\Genius_Book_Topic_Editor\Auto_Sync_MD_To_GitHub.bat"
    shortcut.WorkingDirectory = r"D:\Antigravity - Agent\Genius_Book_Topic_Editor"
    shortcut.Description = "1-Click Auto Sync Markdown Files to GitHub Book"
    shortcut.IconLocation = r"%SystemRoot%\System32\shell32.dll,44"  # Star / sync icon
    shortcut.Save()
    print("Desktop shortcut created successfully:", shortcut_path)

if __name__ == "__main__":
    create_desktop_shortcut()
