import os
import subprocess
from pathlib import Path


def open_application(app_name):
    app_name = app_name.lower()

    aliases = {
        "vscode": "Code.exe",
        "vs code": "Code.exe",
        "chrome": "chrome.exe",
        "edge": "msedge.exe",
        "calculator": "calc.exe",
        "notepad": "notepad.exe",
        "paint": "mspaint.exe",
        "cmd": "cmd.exe",
        "powershell": "powershell.exe"
    }

    try:
        if app_name in aliases:
            subprocess.Popen(aliases[app_name])
            return True
    except:
        pass

    start_menu_locations = [
        Path(os.environ["ProgramData"])
        / "Microsoft/Windows/Start Menu/Programs",

        Path(os.environ["APPDATA"])
        / "Microsoft/Windows/Start Menu/Programs"
    ]

    for location in start_menu_locations:
        if not location.exists():
            continue

        for shortcut in location.rglob("*.lnk"):
            if app_name in shortcut.stem.lower():
                os.startfile(shortcut)
                return True

    return False