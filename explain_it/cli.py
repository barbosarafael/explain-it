"""explain "question": creates a lesson and opens it.

The path of the finished lesson goes to standard output, so other programs can call this
command and show the file. Progress and problems go to standard error. The exit code is 0
when the lesson is ready and 1 when it is not.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
import webbrowser
from datetime import datetime
from pathlib import Path

from . import ROOT, SIZES, ai, request
from .build import build, interface_text, status_page

MAX_CONTEXT = 60_000  # characters
SIZE_WORDS = {"curta": "short", "curto": "short", "média": "medium", "media": "medium", "médio": "medium", "completa": "full", "completo": "full"}


def say(message):
    print(message, file=sys.stderr, flush=True)


def lessons_folder():
    return Path(os.environ.get("EXPLAIN_IT_LESSONS") or ROOT / "lessons")


def slug(question):
    plain = unicodedata.normalize("NFKD", question).encode("ascii", "ignore").decode().lower()
    words = re.sub(r"[^a-z0-9]+", "-", plain).strip("-")
    if len(words) <= 60 and words:
        return words
    return (words[:50].rstrip("-") + "-" + hashlib.sha1(question.lower().encode()).hexdigest()[:6]).strip("-")


def base_name(question, size, lang, context):
    name = f"{slug(question)}-{size}"
    if lang != "pt-BR":
        name += f"-{slug(lang)}"
    return name + (f"-{hashlib.sha1(context.encode()).hexdigest()[:8]}" if context else "")


def find_ready(question, size, lang="pt-BR", context=""):
    """The newest finished lesson for the same request, if there is one."""
    base = lessons_folder() / base_name(question, size, lang, context)
    ready = [p for p in [base, *base.parent.glob(base.name + "-v*")] if (p / "lesson.json").is_file()]
    return max(ready, key=lambda p: (p / "lesson.json").stat().st_mtime) / "index.html" if ready else None


def new_folder(question, size, lang, context):
    base, n = lessons_folder() / base_name(question, size, lang, context), 1
    folder = base
    while (folder / "lesson.json").is_file():
        n += 1
        folder = base.with_name(f"{base.name}-v{n}")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def replace(source, target):
    """Windows refuses while the browser is reading the file, which takes an instant: try again."""
    for attempt in range(50):
        try:
            return os.replace(source, target)
        except PermissionError:
            if attempt == 49:
                raise
            time.sleep(0.1)


def write(path, text):
    """Replace the file in one step, so a browser never sees half of it."""
    draft = path.with_name(path.name + ".tmp")
    draft.write_text(text, encoding="utf-8", newline="\n")
    replace(draft, path)


def show(path):
    webbrowser.open(path.resolve().as_uri())


def create(question, size="medium", lang="pt-BR", context="", open_it=False):
    """Create the lesson and return (path, None), or (None, reason) when it could not be made."""
    words, started = interface_text(lang, "command"), time.monotonic()
    folder = new_folder(question, size, lang, context)
    page = folder / "index.html"
    until = time.time() + ai.TIMEOUT + 60

    def fail(reason, details=()):
        details = [reason, *(d for d in details if d)]
        write(page, status_page("failed", question, lang, details=details[:9]))
        return None, details

    write(page, status_page("writing", question, lang, until))
    say(words["writing"])
    if open_it:
        show(page)
    try:
        content = ai.ask(request.new_lesson(question, size, lang, context), web=not context)
        write(folder / "content.js", content + "\n")
        lesson = build(content, lang, question)
    except ai.AIError as error:
        return fail(words[error.key].format(**error.values), [error.detail])
    except KeyboardInterrupt:
        fail(words["stopped"])
        raise
    except Exception as error:  # never leave the waiting page open forever
        return fail(f"{type(error).__name__}: {error}")
    record = {
        "question": question, "size": size, "lang": lang, "from_material": bool(context),
        "created": datetime.now().astimezone().isoformat(timespec="seconds"),
        "seconds": round(time.monotonic() - started),
    }
    write(folder / "lesson.json", json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    write(page, lesson)
    return page, None


def explain(question, size="medium", lang="pt-BR", context="", new=False, open_it=True):
    ready = None if new else find_ready(question, size, lang, context)
    if ready:
        if open_it:
            show(ready)
        return ready, None
    return create(question, size, lang, context, open_it)


def size_option(value):
    size = SIZE_WORDS.get(value.lower(), value.lower())
    if size not in SIZES:
        raise argparse.ArgumentTypeError(f"use {', '.join(SIZES)} (or curta, média, completa)")
    return size


def list_lines():
    """One line per finished lesson, newest first: the question and the date."""
    found = []
    for folder in lessons_folder().glob("*"):
        try:
            record = json.loads((folder / "lesson.json").read_text(encoding="utf-8"))
            found.append((datetime.fromisoformat(record["created"]), " ".join(str(record["question"]).split())))
        except (OSError, ValueError, KeyError, TypeError):  # not finished, or a broken record: leave it out
            continue
    found.sort(key=lambda item: item[0].timestamp(), reverse=True)
    return [f"{question} - {when:%d/%m/%Y %H:%M}" for when, question in found]


def main(argv=None):
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):  # accents come out right in any Windows terminal
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="explain", description="Turn a question into a visual lesson.")
    parser.add_argument("question", nargs="*", help='for example: explain "O que é cache?"')
    parser.add_argument("--size", type=size_option, default="medium", help="short, medium (default) or full")
    parser.add_argument("--context", metavar="FILE", help="material the lesson must be based on; - reads standard input")
    parser.add_argument("--lang", default="pt-BR", help="language of the lesson (default: pt-BR)")
    parser.add_argument("--new", action="store_true", help="create another lesson even if one exists")
    parser.add_argument("--no-open", action="store_true", help="do not open the browser")
    parser.add_argument("--box", action="store_true", help="ask for the question in a small window")
    parser.add_argument("--list", action="store_true", help="list every finished lesson, newest first")
    args = parser.parse_args(argv)
    if args.list:
        print("\n".join(list_lines()) or "Nenhuma explicação pronta ainda.")
        return 0
    if args.box:
        from .box import run

        return run(args.lang)
    question = " ".join(" ".join(args.question).split())
    if not question:
        parser.error("write a question")
    context = ""
    if args.context:
        try:
            context = sys.stdin.read() if args.context == "-" else Path(args.context).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            parser.error(f"could not read the material: {error}")
        if len(context) > MAX_CONTEXT:
            parser.error(f"the material has {len(context)} characters; the limit is {MAX_CONTEXT}")
    page, reason = explain(question, args.size, args.lang, context.strip(), args.new, not args.no_open)
    if reason:
        for line in reason:
            say(line)
        return 1
    print(page.resolve())
    return 0
