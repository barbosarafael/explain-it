"""Open a lesson in several screen sizes and look for layout and quiz defects.

Install:  pip install playwright && playwright install chromium
Usage:    python tests/test_lesson.py examples/api-vs-mcp/index.html
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

SCREEN_SIZES = [
    (930, 543), (930, 600), (1366, 650), (1100, 760), (1366, 900), (1920, 1000),
    (700, 543), (600, 640), (768, 1024), (375, 720), (390, 844), (360, 640),
]
MAX_SCREENS = 60

# Looks for scrolling, content outside the stage, overlapping blocks and clipped options
LAYOUT_CHECK = """() => {
  const errors = [], ui = document.getElementById('ui');
  const stage = document.getElementById('stage').getBoundingClientRect();
  const root = document.documentElement;
  if (root.scrollHeight > innerHeight + 1) errors.push('needs scrolling');
  if (root.scrollWidth > innerWidth) errors.push('wider than the screen');
  const blocks = ui.hidden ? [...document.querySelectorAll('#hd,#v,#tx')] : [...ui.children];
  const boxes = blocks.map(b => b.getBoundingClientRect());
  const nameOf = b => b.id || b.className || b.tagName;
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


def answer_until_revealed(page, report):
    """Try the options in order until the answer shows; return the right option's id."""
    option_ids = page.eval_on_selector_all(".op button", "bs => bs.map(b => b.dataset.j)")
    for attempt, option_id in enumerate(option_ids, 1):
        if page.locator(".op .ok").count():
            break
        page.click(f'.op [data-j="{option_id}"]')
        report(page.evaluate(LAYOUT_CHECK))
        right = page.locator(".op .ok")
        if attempt == 1 and right.count() and right.get_attribute("data-j") != option_id:
            report(["the 1st miss already revealed the right answer"])
    return page.locator(".op .ok").get_attribute("data-j")


def check_lesson(browser, url, width, height):
    page = browser.new_context(
        viewport={"width": width, "height": height}, reduced_motion="reduce"
    ).new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(f"script error: {e}"))
    page.goto(url)
    right_answers, screens, questions = {}, 0, 0
    while page.locator(".score").count() == 0 and screens < MAX_SCREENS:
        screens += 1
        report = lambda found, n=screens: errors.extend(f"screen {n}: {x}" for x in found)
        report(page.evaluate(LAYOUT_CHECK))
        if page.locator(".op button").count() and page.locator("#ui").is_visible():
            questions += 1
            right_answers[page.inner_text("#ui h2")] = answer_until_revealed(page, report)
        page.click("#nx")
    if page.locator(".score").count() == 0:
        return screens, questions, errors + ["the lesson never reached the result"]
    errors += [f"result: {x}" for x in page.evaluate(LAYOUT_CHECK)]

    # Redo the missing questions, now with the right answers
    if page.locator("#rf").count():
        page.click("#rf")
        for _ in range(questions):
            if page.locator(".score").count():
                break
            page.click(f'.op [data-j="{right_answers[page.inner_text("#ui h2")]}"]')
            page.click("#nx")
        if page.locator("#rf").count() or not page.locator(".score").count():
            errors.append("answering everything right on retry did not complete the quiz")
    return screens, questions, errors


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    lesson = Path(sys.argv[1]).resolve()
    if not lesson.is_file():
        sys.exit(f"File not found: {lesson}")
    failed = False
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width, height in SCREEN_SIZES:
            screens, questions, errors = check_lesson(browser, lesson.as_uri(), width, height)
            failed |= bool(errors)
            print(f"{width}x{height}: {screens} screens, {questions} questions, {'FAILED' if errors else 'ok'}")
            for error in dict.fromkeys(errors):
                print("   -", error)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
