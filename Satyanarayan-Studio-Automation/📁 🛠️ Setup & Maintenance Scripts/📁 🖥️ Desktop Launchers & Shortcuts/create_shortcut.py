import os
import sys

def main():
    try:
        import win32com.client
    except ImportError:
        # Fallback to powershell via clean ascii or vbs
        pass

    try:
        import win32com.client
        shell = win32com.client.Dispatch("WScript.Shell")
        desktop = shell.SpecialFolders("Desktop")
        shortcut_path = os.path.join(desktop, "Satyanarayan Studio Automation.lnk")
        working_dir = r"D:\Antigravity - Agent\📁 🎬 Satyanarayan-Studio-Automation"
        bat_target = os.path.join(working_dir, "⚡ Start Satyanarayan Studio Automation.bat")
        
        shortcut = shell.CreateShortcut(shortcut_path)
        shortcut.TargetPath = "cmd.exe"
        shortcut.Arguments = f'/k cd /d "{working_dir}" && "{bat_target}"'
        shortcut.WorkingDirectory = working_dir
        shortcut.Description = "Satyanarayan Studio Automation - Master Production Engine"
        shortcut.Save()
        print("SUCCESS:", shortcut_path)
    except Exception as e:
        print("Fallback to VBScript due to:", e)
        vbs_path = os.path.join(os.path.dirname(__file__), "make_lnk.vbs")
        with open(vbs_path, "w", encoding="utf-8") as f:
            f.write(f'''
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = oWS.SpecialFolders("Desktop") & "\\Satyanarayan Studio Automation.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "cmd.exe"
oLink.Arguments = "/k cd /d ""{working_dir}"" && ""{bat_target}"""
oLink.WorkingDirectory = "{working_dir}"
oLink.Save
''')
        import subprocess
        subprocess.run(["cscript", "//nologo", vbs_path])
        print("SUCCESS via VBScript")

if __name__ == "__main__":
    main()
