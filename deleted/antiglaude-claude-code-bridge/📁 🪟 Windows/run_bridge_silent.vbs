Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
repoDir = fso.GetParentFolderName(fso.GetParentFolderName(WScript.ScriptFullName))
WshShell.CurrentDirectory = repoDir
WshShell.Run "cmd /c if exist .venv\Scripts\activate.bat (call .venv\Scripts\activate.bat) && python -m gateway.cli start", 0, False
