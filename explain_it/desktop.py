"""Add the keyboard shortcut and the app menu entry.

Usage:  python -m explain_it.desktop [--shortcut "<Ctrl><Alt>e"] [--command ~/.local/bin/explain]
"""
import argparse
import ast
import os
import shutil
import subprocess
from pathlib import Path

LIST = "org.gnome.settings-daemon.plugins.media-keys"
ITEM = LIST + ".custom-keybinding"
PATH = "/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/explain-it/"


def gsettings(*args):
    return subprocess.run(["gsettings", *args], capture_output=True, text=True, check=True).stdout.strip()


def add_shortcut(command, keys):
    """Return True when GNOME accepted the shortcut. Other shortcuts are left alone."""
    if not shutil.which("gsettings"):
        return False
    try:
        current = ast.literal_eval(gsettings("get", LIST, "custom-keybindings").removeprefix("@as "))
        for key, value in (("name", "explain-it"), ("command", f"{command} --box"), ("binding", keys)):
            gsettings("set", f"{ITEM}:{PATH}", key, value)
        if PATH not in current:
            gsettings("set", LIST, "custom-keybindings", str([*current, PATH]))
    except (subprocess.CalledProcessError, ValueError, SyntaxError):
        return False
    return True


def add_menu_entry(command):
    folder = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "applications"
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "explain-it.desktop"
    entry.write_text(
        "[Desktop Entry]\nType=Application\nName=explain-it\nComment=Turn a question into a visual lesson\n"
        f'Exec="{command}" --box\nIcon=help-browser\nCategories=Education;\nTerminal=false\n',
        encoding="utf-8",
    )
    return entry


def main():
    parser = argparse.ArgumentParser(description="Add the keyboard shortcut and the app menu entry")
    parser.add_argument("--shortcut", default="<Ctrl><Alt>e")
    parser.add_argument("--command", default=str(Path.home() / ".local" / "bin" / "explain"))
    args = parser.parse_args()
    add_menu_entry(args.command)
    print('App menu: search for "explain-it".')
    if add_shortcut(args.command, args.shortcut):
        print(f"Shortcut: {args.shortcut}")
    else:
        print(f"Shortcut: could not be added here. In your system settings, assign a key to: {args.command} --box")


if __name__ == "__main__":
    main()
