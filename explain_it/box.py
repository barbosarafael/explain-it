"""The small window that opens with the keyboard shortcut.

Windows uses tkinter. Linux uses GTK, then tkinter, then zenity, whichever is there.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from . import WINDOWS, window_tk
from .build import interface_text
from .cli import explain, find_ready

SYSTEM_PYTHON = "/usr/bin/python3"  # GTK is installed there, not in this project's environment
SEPARATOR = "\x1f"


def has_tk():
    try:
        import tkinter

        root = tkinter.Tk()
        root.destroy()
    except Exception:  # not installed, or no screen
        return False
    return True


def zenity(*options):
    done = subprocess.run(["zenity", *options], capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout.rstrip("\n")


def ask_with_gtk(words):
    """Return (question, size), () when the person gives up, or None when there is no GTK."""
    if WINDOWS or not Path(SYSTEM_PYTHON).exists():
        return None
    done = subprocess.run(
        [SYSTEM_PYTHON, str(Path(__file__).with_name("window.py"))],
        input=json.dumps(words), capture_output=True, text=True, encoding="utf-8",
    )
    if done.returncode:
        return None
    if not done.stdout.strip():
        return ()
    answer = json.loads(done.stdout)
    return answer["question"], answer["size"]


def ask_with_zenity(words):
    """Same as above. Enter does not send the form here, so it is the last resort."""
    if not shutil.which("zenity"):
        return None
    sizes = words["boxSizes"]
    code, answer = zenity(
        "--forms", f"--title={words['boxTitle']}", f"--text={words['boxText']}", f"--separator={SEPARATOR}",
        f"--add-entry={words['boxQuestion']}",
        f"--add-combo={words['boxSize']}", f"--combo-values={'|'.join(sizes.values())}",
        f"--ok-label={words['boxGo']}", f"--cancel-label={words['boxCancel']}", "--width=460",
    )
    question, _, picked = answer.partition(SEPARATOR)
    question = " ".join(question.split())
    if code or not question:
        return ()
    # Nothing picked means the default size
    return question, next((key for key, label in sizes.items() if label == picked.strip()), "medium")


def ask_ready(words):
    """There is a lesson already: "open" it, make a "new" one, or "" to give up."""
    if has_tk():
        return window_tk.ask_ready(words)
    if not shutil.which("zenity"):
        return "open"
    code, picked = zenity(
        "--question", f"--title={words['boxTitle']}", f"--text={words['boxExists']}", "--width=360",
        f"--ok-label={words['boxOpen']}", f"--cancel-label={words['boxCancel']}", f"--extra-button={words['boxNew']}",
    )
    return "new" if picked == words["boxNew"] else "" if code else "open"


def run(lang="pt-BR"):
    words = interface_text(lang, "command")
    answer = ask_with_gtk(words)
    if answer is None:
        answer = window_tk.ask_question(words) if has_tk() else ask_with_zenity(words)
    if answer is None:
        print("The small window needs one of these: sudo apt install python3-gi gir1.2-gtk-3.0", file=sys.stderr)
        return 1
    if not answer:
        return 0
    question, size = answer
    choice = ask_ready(words) if find_ready(question, size, lang) else "open"
    if not choice:
        return 0
    try:
        # The browser shows the progress, the lesson and any problem
        page, reason = explain(question, size, lang, new=choice == "new")
    except Exception as error:  # there is no terminal to show it
        if has_tk():
            window_tk.show_error(words, f"{type(error).__name__}: {error}")
        raise
    return 1 if reason else 0
