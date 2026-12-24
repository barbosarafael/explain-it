"""Join the template and a lesson's content into one HTML file.

Usage:  python -m explain_it.build examples/api-vs-mcp/content.js [--lang pt-BR]
"""
import argparse
import html
import json
import re
from pathlib import Path

from . import ROOT


def interface_text(lang, part):
    """Fixed words, for the "lesson" or the "command". Languages without a file fall back to English."""
    path = ROOT / "template" / "ui" / f"{lang}.json"
    if not path.is_file():
        path = path.with_name("en.json")
    return json.loads(path.read_text(encoding="utf-8"))[part]


def build(content, lang="pt-BR", title="explain-it"):
    if re.search(r"</script", content, re.I):
        raise ValueError("the content must not contain a closing script tag")
    words = interface_text(lang, "lesson")
    parts = {
        "LANG": html.escape(lang),
        "TITLE": html.escape(title),
        "UI": json.dumps(words, ensure_ascii=False),
        "BROKEN": json.dumps(words["broken"], ensure_ascii=False),
        "CONTENT": content.strip(),
    }
    page = (ROOT / "template" / "page.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{(LANG|TITLE|UI|BROKEN|CONTENT)\}\}", lambda m: parts[m[1]], page)


def status_page(state, question, lang, until=0, details=()):
    """The page shown while a lesson is being made, or when it could not be made."""
    words, failed = interface_text(lang, "command"), state == "failed"
    items = "".join(f"<li>{html.escape(d)}</li>" for d in details)
    parts = {
        "LANG": html.escape(lang),
        "HEADING": html.escape(words["failed" if failed else "preparing"]),
        "QUESTION": html.escape(question),
        "MESSAGE": html.escape(words["failedHint" if failed else state]),
        "DETAILS": f"<ul>{items}</ul>" if items else "",
        "WAITING": "hidden" if failed else "",
        "UNTIL": "0" if failed else str(int(until * 1000)),
        "STOPPED": json.dumps(words["stopped"], ensure_ascii=False),
        "STOPPED_HINT": json.dumps(words["stoppedHint"], ensure_ascii=False),
    }
    page = (ROOT / "template" / "status.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: parts[m[1]], page)


def main():
    parser = argparse.ArgumentParser(description="Build a lesson's index.html from its content.js")
    parser.add_argument("content", type=Path)
    parser.add_argument("--lang", default="pt-BR")
    args = parser.parse_args()
    out = args.content.with_name("index.html")
    out.write_text(build(args.content.read_text(encoding="utf-8"), args.lang), encoding="utf-8", newline="\n")
    print(out)


if __name__ == "__main__":
    main()
