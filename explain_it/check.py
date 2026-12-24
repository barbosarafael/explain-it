"""Open a lesson in a browser and look for content, drawing, quiz and layout defects.

Usage:  python -m explain_it.check lessons/<topic>/index.html [--size medium]
"""
import argparse
import os
import re
import sys
from pathlib import Path

from . import SIZES

SCREEN_SIZES = [
    (930, 543), (930, 600), (1366, 650), (1100, 760), (1366, 900), (1920, 1000),
    (700, 543), (600, 640), (768, 1024), (375, 720), (390, 844), (360, 640),
]
MAX_TITLE, MAX_TEXT, MAX_QUESTION, MAX_LABEL, MAX_WHY, MAX_RUN = 45, 125, 90, 32, 90, 9

# Looks for scrolling, content outside the stage, overlapping blocks and clipped options
LAYOUT_CHECK = """() => {
  const errors = [], ui = document.getElementById('ui');
  const stage = document.getElementById('stage').getBoundingClientRect();
  const root = document.documentElement;
  if (root.scrollHeight > innerHeight + 1) errors.push('needs scrolling');
  if (root.scrollWidth > innerWidth) errors.push('wider than the screen');
  const blocks = ui.hidden ? [...document.querySelectorAll('#hd,#v,#tx')] : [...ui.children];
  const boxes = blocks.map(b => b.getBoundingClientRect());
  const names = {hd: 'title', v: 'drawing', tx: 'text', qs: 'question drawing', fb: 'feedback', rv: 'review button', op: 'options', 'op ln': 'options', H2: 'question'};
  const nameOf = b => names[b.id || b.className || b.tagName] || b.id || b.className || b.tagName;
  boxes.forEach((a, i) => {
    if (a.top < stage.top + 6 || a.bottom > stage.bottom - 6 || a.left < stage.left || a.right > stage.right)
      errors.push('outside the stage: ' + nameOf(blocks[i]));
    for (let j = 0; j < i; j++) {
      const c = boxes[j];
      if (a.left < c.right - 1 && c.left < a.right - 1 && a.top < c.bottom - 1 && c.top < a.bottom - 1)
        errors.push('overlap: ' + nameOf(blocks[j]) + ' and ' + nameOf(blocks[i]));
    }
  });
  ui.querySelectorAll('.op button').forEach(b => {
    if (b.scrollWidth > b.clientWidth + 1) errors.push('clipped option: ' + b.innerText);
  });
  return errors;
}"""

# Looks inside a finished drawing, in drawing units: text cut off, overlapping, spilling out of its
# box, covered, too small or with too little contrast
DRAWING_CHECK = """selector => {
  const errors = [], svg = document.querySelector(selector), [, , W, H] = svg.getAttribute('viewBox').split(' ').map(Number);
  if (/undefined|NaN/.test(svg.innerHTML)) errors.push('the drawing uses something that does not exist (undefined or NaN)');
  if (!svg.querySelector('path,rect,circle,ellipse,polygon,line')) errors.push('the drawing is empty');
  const m = svg.getScreenCTM().inverse();
  const inUnits = el => { const r = el.getBoundingClientRect(); return {l: r.left * m.a + m.e, r: r.right * m.a + m.e, t: r.top * m.d + m.f, b: r.bottom * m.d + m.f}; };
  const luminance = c => { const v = c.match(/[\\d.]+/g).slice(0, 3).map(x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
  const contrast = (a, b) => { const [x, y] = [luminance(a), luminance(b)].sort((p, q) => q - p); return (x + .05) / (y + .05); };
  const all = [...svg.querySelectorAll('text,rect')].filter(e => !e.closest('.go'));
  const items = all.map(el => ({el, text: el.tagName == 'text', words: el.textContent.trim(), fill: getComputedStyle(el).fill, ...inUnits(el)}));
  const texts = items.filter(i => i.text && i.words);
  texts.forEach(t => {
    const name = '"' + t.words + '"', cx = (t.l + t.r) / 2, cy = (t.t + t.b) / 2, at = items.indexOf(t);
    if (t.l < 2 || t.r > W - 2 || t.t < -6 || t.b > H + 6) errors.push('text cut off at the edge of the drawing: ' + name);
    const size = parseFloat(getComputedStyle(t.el).fontSize) * t.el.getCTM().a / svg.getCTM().a;
    if (size < 25.5) errors.push('text too small (' + Math.round(size) + ', use 28 or more): ' + name);
    // What is really painted at the middle of the text, whatever its shape
    const svgBox = svg.getScreenCTM(), stack = document.elementsFromPoint(cx * svgBox.a + svgBox.e, cy * svgBox.d + svgBox.f)
      .filter(e => svg.contains(e) && e != svg && !['text', 'tspan'].includes(e.tagName) && getComputedStyle(e).fill != 'none' && !e.closest('.go'));
    const after = e => t.el.compareDocumentPosition(e) & Node.DOCUMENT_POSITION_FOLLOWING;
    // The same words drawn again on top are fine: that is how a piece gets updated
    if (items.slice(at + 1).some(o => o.text && o.words == t.words && Math.abs(o.l - t.l) < 3 && Math.abs(o.t - t.t) < 3)) return;
    if (stack.some(after)) errors.push('text hidden behind a shape: ' + name);
    const below = stack.find(e => !after(e)), under = below && {fill: getComputedStyle(below).fill, ...inUnits(below)};
    if (below && below.tagName == 'rect' && (t.l < under.l - 2 || t.r > under.r + 2)) errors.push('text wider than its box: ' + name);
    const back = under ? under.fill : getComputedStyle(document.getElementById('stage')).backgroundColor;
    if (contrast(t.fill, back) < 3) errors.push('text hard to read against its background: ' + name);
    texts.slice(texts.indexOf(t) + 1).forEach(o => {
      if (o.words == t.words && Math.abs(o.l - t.l) < 3) return;
      const dx = Math.min(t.r, o.r) - Math.max(t.l, o.l);
      const trim = i => (i.b - i.t) * .22;
      const dy = Math.min(t.b - trim(t), o.b - trim(o)) - Math.max(t.t + trim(t), o.t + trim(o));
      if (dx > 2 && dy > 2) errors.push('texts on top of each other: ' + name + ' and "' + o.words + '"');
    });
  });
  return errors;
}"""


def plain(label):
    return re.sub(r"<[^>]+>", "", label or "")


def sentences(text):
    return len(re.findall(r"[.!?…]+[”\"')]*(?=\s+[A-ZÀ-Ý0-9“\"/]|\s*$)", text.strip())) or 1


def check_content(lesson, size=None):
    """Rules from METHOD.md that can be counted. `lesson` is window.LESSON."""
    errors, screens = [], lesson["screens"]
    questions = [s for s in screens if s["kind"] == "question"]
    finals = [s for s in questions if s["final"]]
    size = size or lesson.get("size")
    if size not in SIZES:
        return [f"size must be one of {', '.join(SIZES)}, not {size!r}"]
    if lesson.get("size") != size:
        errors.append(f"size is {lesson.get('size')!r}, but {size!r} was asked for")
    low, high, count, at_end = SIZES[size]
    if not low <= len(screens) <= high:
        errors.append(f"{len(screens)} screens, but {size} needs {low} to {high}, questions included")
    if len(questions) != count:
        errors.append(f"{len(questions)} questions, but {size} needs {count}")
    if len(finals) != at_end or screens[-at_end:] != finals:
        errors.append(f"the last {at_end} screen(s) must be the only questions with final: true")
    ids = [s.get("id") for s in screens]
    if None in ids or len(set(ids)) != len(ids):
        errors.append("every screen needs its own id")
    run = 0
    for n, s in enumerate(screens, 1):
        if s["kind"] == "frame":
            run += 1
            if run == MAX_RUN + 1:
                errors.append(f"screen {n}: more than {MAX_RUN} frames in a row without a question")
            title, text = s.get("title") or "", s.get("text") or ""
            if not s.get("part"):
                errors.append(f"screen {n}: missing part")
            if not 0 < len(title) <= MAX_TITLE:
                errors.append(f"screen {n}: title has {len(title)} characters, use 1 to {MAX_TITLE}")
            if not 0 < len(text) <= MAX_TEXT:
                errors.append(f"screen {n}: text has {len(text)} characters, use 1 to {MAX_TEXT}")
            if sentences(text) > 2:
                errors.append(f"screen {n}: text has {sentences(text)} sentences, use at most 2")
            continue
        run = 0
        if len(s["question"]) > MAX_QUESTION:
            errors.append(f"screen {n}: question has {len(s['question'])} characters, use up to {MAX_QUESTION}")
        if len(s["options"]) != 3 or sum(o["right"] for o in s["options"]) != 1:
            errors.append(f"screen {n}: needs 3 options, exactly one of them right")
        for o in s["options"]:
            if not 0 < len(plain(o["label"])) <= MAX_LABEL:
                errors.append(f"screen {n}: option \"{plain(o['label'])}\" must have 1 to {MAX_LABEL} characters")
            if not o.get("why") or len(o["why"]) > MAX_WHY:
                errors.append(f"screen {n}: option \"{plain(o['label'])}\" needs a why of up to {MAX_WHY} characters")
            earlier = [x["id"] for x in screens[: n - 1] if x["kind"] == "frame"]
            if not o["right"] and o.get("review") not in earlier:
                errors.append(f"screen {n}: option \"{plain(o['label'])}\" must review the id of an earlier frame")
    return errors


def launch(p):
    """Open the browser that came with the installation or, without it, Edge or Chrome from this computer."""
    from playwright.sync_api import Error

    choice, first = os.environ.get("EXPLAIN_IT_BROWSER"), None
    for channel in [choice] if choice else [None, "msedge", "chrome"]:
        try:
            return p.chromium.launch(channel=channel)
        except Error as error:
            first = first or error
    raise first


def check_browser():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        launch(p).close()


def open_page(browser, url, width, height, errors):
    page = browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce").new_page()
    page.set_default_timeout(8000)
    page.on("pageerror", lambda e: errors.append(f"script error: {e}"))
    page.goto(url)
    page.evaluate("() => document.fonts.ready.then(() => null)")
    return page


def check_drawings(page, screens):
    errors = []
    for n, s in enumerate(screens):
        page.evaluate("n => LESSON.show(n)", n)
        selector = "#v" if s["kind"] == "frame" else "#qs"
        errors += [f"screen {n + 1}: {x}" for x in page.evaluate(DRAWING_CHECK, selector)]
        if s["kind"] == "question":
            page.click(f".op [data-j='{[o['right'] for o in s['options']].index(True)}']")
            errors += [f"screen {n + 1}, answered: {x}" for x in page.evaluate(DRAWING_CHECK, selector)]
    return errors


def check_layout(page, screens):
    """Walk the whole lesson as a learner who misses, reviews and then retries everything."""
    errors = []
    for n, s in enumerate(screens, 1):
        report = lambda n=n: errors.extend(f"screen {n}: {x}" for x in page.evaluate(LAYOUT_CHECK))
        report()
        if s["kind"] == "question":
            right = [o["right"] for o in s["options"]].index(True)
            wrong = [j for j in range(3) if j != right]
            page.click(f".op [data-j='{wrong[0]}']")
            report()
            if page.locator(".op .ok").count():
                errors.append(f"screen {n}: the 1st miss already revealed the right answer")
            page.click("#rv")
            page.click("#nx")
            page.click(f".op [data-j='{wrong[1]}']")
            report()
        page.click("#nx")
    errors += [f"result: {x}" for x in page.evaluate(LAYOUT_CHECK)]
    page.click("#rf")
    for s in [s for s in screens if s["kind"] == "question" and s["final"]]:
        page.click(f".op [data-j='{[o['right'] for o in s['options']].index(True)}']")
        page.click("#nx")
    if page.locator("#rf").count() or not page.locator(".score").count():
        errors.append("answering everything right on retry did not complete the quiz")
    return errors


def check_lesson(path, size=None, log=lambda message: None):
    """Return the list of defects found, most basic first. An empty list means the lesson is fine."""
    from playwright.sync_api import Error, sync_playwright

    url, found = Path(path).resolve().as_uri(), []
    with sync_playwright() as p:
        browser = launch(p)
        page = open_page(browser, url, 1100, 760, found)
        lesson = page.evaluate("() => window.LESSON && {size: LESSON.size, screens: LESSON.screens}")
        if not lesson or not lesson["screens"]:
            return found or ["the page has no lesson: call lesson({...}) once"]
        found += check_content(lesson, size)
        try:
            found += check_drawings(page, lesson["screens"])
            if found:  # layout only makes sense once content and drawings are right
                return list(dict.fromkeys(found))
            for width, height in SCREEN_SIZES:
                errors = []
                page = open_page(browser, url, width, height, errors)
                errors += check_layout(page, lesson["screens"])
                page.context.close()
                log(f"{width}x{height}: {'FAILED' if errors else 'ok'}")
                found += [f"{width}x{height}, {x}" for x in errors]
        except Error as error:
            found.append("the lesson stopped working while being checked: " + str(error).splitlines()[0])
    return list(dict.fromkeys(found))


def main():
    parser = argparse.ArgumentParser(description="Check a lesson")
    parser.add_argument("lesson", type=Path)
    parser.add_argument("--size", choices=SIZES)
    args = parser.parse_args()
    if not args.lesson.is_file():
        sys.exit(f"File not found: {args.lesson}")
    found = check_lesson(args.lesson, args.size, print)
    for error in found:
        print(" -", error)
    print("FAILED" if found else "ok")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
