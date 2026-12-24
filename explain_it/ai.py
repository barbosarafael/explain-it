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
import subprocess
import tempfile
from pathlib import Path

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
    return shlex.split(choice) if isinstance(choice, str) else list(choice)


def ask(request, web=True):
    """Send the request and return the lesson's content.js."""
    command = command_for(chosen(), web)
    if not shutil.which(command[0]):
        raise AIError("noAI", name=command[0])
    # An empty folder, so the tool finds no project files or instructions
    with tempfile.TemporaryDirectory() as folder:
        try:
            done = subprocess.run(
                command, input=request, cwd=folder, capture_output=True, text=True, encoding="utf-8", timeout=TIMEOUT
            )
        except subprocess.TimeoutExpired:
            raise AIError("aiTimeout") from None
    if done.returncode:
        raise AIError("aiFailed", (done.stderr.strip() or done.stdout.strip())[-600:])
    content = extract(done.stdout)
    if not content:
        raise AIError("noLesson", done.stdout.strip()[-600:])
    return content


def extract(answer):
    """The lesson is the longest code block that calls lesson(...), or the whole answer."""
    blocks = [b for b in re.findall(r"^```[a-z]*\s*\n(.*?)^```", answer, re.S | re.M) if re.search(r"\blesson\(\{", b)]
    if blocks:
        return max(blocks, key=len).strip()
    return answer.strip() if re.match(r"\s*(//|const |lesson\(\{)", answer) and "lesson({" in answer else ""
