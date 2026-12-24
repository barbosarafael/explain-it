"""Install explain-it on Windows for the current user. Started by install.bat.

Downloads nothing. Creates, without administrator rights:
- the `explain` command, in a folder that Windows already has in PATH;
- "explain-it" in the Start menu, with a keyboard shortcut.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

from . import ROOT
from .ai import find

# The values travel as environment variables, so no path can break the script
SHORTCUT_SCRIPT = """
$ErrorActionPreference = 'Stop'
$s = (New-Object -ComObject WScript.Shell).CreateShortcut($env:EXPLAIN_LINK)
$s.TargetPath = $env:EXPLAIN_TARGET
$s.Arguments = '-m explain_it --box'
$s.WorkingDirectory = $env:EXPLAIN_FOLDER
$s.Hotkey = $env:EXPLAIN_KEYS
$s.IconLocation = "$env:SystemRoot\\System32\\shell32.dll,23"
$s.Description = 'Turn a question into a visual lesson'
$s.Save()
"""


def step(message):
    print(f"> {message}", flush=True)


def command_file(python):
    """The text of explain.cmd. The home folder goes in as a variable, in case its name has accents."""
    def portable(path):
        text, home = str(path), os.environ.get("USERPROFILE", "")
        return "%USERPROFILE%" + text[len(home):] if home and text.lower().startswith(home.lower()) else text

    return (
        "@echo off\nrem Created by explain-it's install.bat\nsetlocal\n"
        f'set "PYTHONPATH={portable(ROOT)}"\n"{portable(python)}" -m explain_it %*\n'
    )


def write_command(python, folder):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "explain.cmd"
    encoding = "oem" if os.name == "nt" else "utf-8"  # what the Windows console reads
    path.write_text(command_file(python), encoding=encoding, newline="\r\n")
    return path


def write_shortcut(pythonw, folder, keys):
    folder.mkdir(parents=True, exist_ok=True)
    link = folder / "explain-it.lnk"
    values = {"EXPLAIN_LINK": link, "EXPLAIN_TARGET": pythonw, "EXPLAIN_FOLDER": ROOT, "EXPLAIN_KEYS": keys}
    subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", SHORTCUT_SCRIPT],
        env={**os.environ, **{k: str(v) for k, v in values.items()}}, check=True,
    )
    return link


def main():
    parser = argparse.ArgumentParser(prog="install.bat", description="Install explain-it on Windows")
    parser.add_argument("--shortcut", default="Ctrl+Alt+E", help='for example "Ctrl+Shift+E"')
    args = parser.parse_args()
    python = Path(sys.executable)

    step("Creating the explain command")
    local, roaming = Path(os.environ["LOCALAPPDATA"]), Path(os.environ["APPDATA"])
    write_command(python, local / "Microsoft" / "WindowsApps")

    step("Creating the Start menu entry and the shortcut")
    write_shortcut(python.with_name("pythonw.exe"), roaming / "Microsoft" / "Windows" / "Start Menu" / "Programs", args.shortcut)

    print(f"\nReady. Press {args.shortcut}, or open explain-it from the Start menu.")
    if not find("claude") and not find("codex"):
        print("One thing is missing: install Claude Code (https://claude.com/claude-code) and sign in once.")
    if not shutil.which("explain"):
        print("To use the explain command, close this window and open a new terminal.")


if __name__ == "__main__":
    main()
