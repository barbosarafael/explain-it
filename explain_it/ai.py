"""Ask an AI tool for a lesson. The tool only reads the request and prints an answer: it never
touches files. Which tool to use comes from, in this order:

1. the EXPLAIN_IT_AI environment variable;
2. "ai" in ~/.config/explain-it/config.json;
3. "claude".

The value is the name of a preset below, or any command that reads the request from standard
input and prints the answer, such as ["my-ai", "--quiet"].
"""
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import tempfile
from pathlib import Path

from . import WINDOWS

CONFIG = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "explain-it" / "config.json"
TIMEOUT = 15 * 60  # seconds for one answer


class AIError(Exception):
    """`key` names the message to show; `detail` is what the tool said."""

    def __init__(self, key, detail="", **values):
        super().__init__(key)
        self.key, self.detail, self.values = key, detail, values


def claude(web):
    tools = "WebSearch,WebFetch" if web else ""
    command = ["claude", "-p", "--safe-mode", "--strict-mcp-config", "--no-session-persistence", "--tools", tools]
    return command + (["--allowedTools", tools] if web else [])


def codex(web):
    return ["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "-"]


PRESETS = {"claude": claude, "codex": codex}


def chosen():
    choice = os.environ.get("EXPLAIN_IT_AI")
    if not choice and CONFIG.is_file():
        choice = json.loads(CONFIG.read_text(encoding="utf-8")).get("ai")
    return choice or "claude"


def command_for(choice, web):
    if isinstance(choice, str) and choice in PRESETS:
        return PRESETS[choice](web)
    if not isinstance(choice, str):
        return list(choice)
    if Path(choice).is_file():
        return [choice]
    # Windows paths have backslashes, which the default rules would remove
    return [part.strip('"') for part in shlex.split(choice, posix=False)] if WINDOWS else shlex.split(choice)


def find(name):
    """Full path of the tool. A keyboard shortcut may start with a short PATH, so look where they install too."""
    usual = [Path.home() / ".local" / "bin", Path.home() / ".claude" / "local"]
    if os.environ.get("APPDATA"):
        usual.append(Path(os.environ["APPDATA"]) / "npm")
    return shutil.which(name) or shutil.which(name, path=os.pathsep.join(map(str, usual)))


def run(command, request, folder):
    """Run the tool without opening a console window. On timeout, stop it and everything it started."""
    alone = {"creationflags": subprocess.CREATE_NO_WINDOW} if WINDOWS else {"start_new_session": True}
    # The request goes in as a file: writing it to a tool that is stuck would block past the time limit on Windows
    with tempfile.TemporaryFile() as given:
        given.write(request.encode("utf-8"))
        given.seek(0)
        process = subprocess.Popen(
            command, stdin=given, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            cwd=folder, text=True, encoding="utf-8", errors="replace", **alone,
        )
    try:
        out, err = process.communicate(timeout=TIMEOUT)
    except BaseException as error:
        if WINDOWS:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True, **alone)
        else:
            os.killpg(process.pid, signal.SIGKILL)
        try:  # something it had just started may still hold the output: do not wait for that
            process.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            pass
        if isinstance(error, subprocess.TimeoutExpired):
            raise AIError("aiTimeout") from None
        raise
    return process.returncode, out, err


def ask(request, web=True):
    """Send the request and return the lesson's content.js."""
    command = command_for(chosen(), web)
    program = find(command[0])
    if not program:
        raise AIError("noAI", name=command[0])
    # An empty folder, so the tool finds no project files or instructions
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        code, out, err = run([program, *command[1:]], request, folder)
    if code:
        raise AIError("aiFailed", (err.strip() or out.strip())[-600:])
    content = extract(out)
    if not content:
        raise AIError("noLesson", out.strip()[-600:])
    return content


def extract(answer):
    """The lesson is the longest code block that calls lesson(...), or the whole answer."""
    blocks = [b for b in re.findall(r"^```[a-z]*\s*\n(.*?)^```", answer, re.S | re.M) if re.search(r"\blesson\(\{", b)]
    if blocks:
        return max(blocks, key=len).strip()
    return answer.strip() if re.match(r"\s*(//|const |lesson\(\{)", answer) and "lesson({" in answer else ""
