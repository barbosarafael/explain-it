"""Tests for the command, the checks and the small window. No real AI is called.

Usage:  python -m unittest discover tests
"""
import contextlib
import importlib.util
import io
import json
import os
import stat
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from explain_it import WINDOWS, ai, box, check, cli, desktop, request, setup_windows, window_tk  # noqa: E402
from explain_it.build import build, status_page  # noqa: E402

GOOD = (ROOT / "tests/fixtures/cache.js").read_text(encoding="utf-8")
FENCE = "```"
HAS_BROWSER = importlib.util.find_spec("playwright") is not None
LINUX_ONLY = unittest.skipIf(WINDOWS, "Linux desktops only")


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        self.opened = []
        env = {"EXPLAIN_IT_LESSONS": str(self.dir / "lessons"), "XDG_DATA_HOME": str(self.dir / "data")}
        for patch in (mock.patch.dict(os.environ, env), mock.patch.object(cli.webbrowser, "open", self.opened.append)):
            patch.start()
            self.addCleanup(patch.stop)

    def program(self, name, code):
        """A small program placed first in PATH."""
        folder = self.dir / "bin"
        folder.mkdir(exist_ok=True)
        path = folder / name
        if WINDOWS:
            path.with_suffix(".py").write_text(code, encoding="utf-8")
            path = path.with_suffix(".cmd")
            path.write_text(f'@"{sys.executable}" -X utf8 "%~dp0{name}.py" %*\n', encoding="utf-8")
        else:
            path.write_text(f"#!{sys.executable}\n{code}", encoding="utf-8")
            path.chmod(path.stat().st_mode | stat.S_IXUSR)
        if not os.environ["PATH"].startswith(str(folder)):
            os.environ["PATH"] = f"{folder}{os.pathsep}{os.environ['PATH']}"
        return path

    def fake_ai(self, *answers):
        """An AI that gives these answers in order, then repeats the last, and keeps every request."""
        (self.dir / "answers.json").write_text(json.dumps(answers), encoding="utf-8")
        path = self.program("fake-ai", f"""
import json, pathlib, sys
d = pathlib.Path({str(self.dir)!r})
n = len(list(d.glob("request-*")))
(d / f"request-{{n}}").write_text(sys.stdin.read(), encoding="utf-8")
a = json.loads((d / "answers.json").read_text(encoding="utf-8"))
print(a[min(n, len(a) - 1)])
""")
        os.environ["EXPLAIN_IT_AI"] = str(path)

    def requests(self):
        return [p.read_text(encoding="utf-8") for p in sorted(self.dir.glob("request-*"))]

    def explain(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(list(args))
        return code, out.getvalue().strip(), err.getvalue()


def answer(content):
    return f"Here it is:\n{FENCE}js\n{content}\n{FENCE}"


class Command(Base):
    def test_question_becomes_a_lesson_and_is_reused(self):
        self.fake_ai(answer(GOOD))
        code, out, _ = self.explain("O que é cache?")
        self.assertEqual(code, 0)
        self.assertIn("lesson({", Path(out).read_text(encoding="utf-8"))
        self.assertEqual(self.opened, [Path(out).as_uri()])  # opened once, while still preparing
        # Same question, written differently: opens at once, without asking the AI
        code, again, _ = self.explain("o que e  CACHE")
        self.assertEqual((code, again, len(self.requests())), (0, out, 1))
        # Asking for another one keeps the first
        code, other, _ = self.explain("O que é cache?", "--new", "--no-open")
        self.assertNotEqual(other, out)
        self.assertTrue(Path(out).is_file())
        self.assertEqual(self.explain("O que é cache?", "--no-open")[1], other)
        self.assertEqual(len(self.opened), 2)

    def test_list_shows_finished_lessons_newest_first(self):
        self.assertEqual(self.explain("--list"), (0, "Nenhuma explicação pronta ainda.", ""))
        lessons = self.dir / "lessons"
        for name, question, created in (
            ("a", "Velha?", "2026-01-05T08:05:00-03:00"),
            ("b", "Repetida?", "2026-12-31T14:30:00-03:00"),
            ("b-v2", "Repetida?", "2026-06-01T10:00:00-03:00"),
            ("c", "Quebrada?", None),
        ):
            (lessons / name).mkdir(parents=True)
            if created:
                record = {"question": question, "created": created, "size": "short"}
                (lessons / name / "lesson.json").write_text(json.dumps(record), encoding="utf-8")
        (lessons / "c" / "index.html").write_text("failed", encoding="utf-8")
        (lessons / "d").mkdir()
        (lessons / "d" / "lesson.json").write_text("{not json", encoding="utf-8")
        code, out, _ = self.explain("--list")
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), [
            "Repetida? - 31/12/2026 14:30", "Repetida? - 01/06/2026 10:00", "Velha? - 05/01/2026 08:05",
        ])

    def test_problems_with_the_ai_are_explained(self):
        for code, words in (("import sys; sys.exit('not signed in')", "not signed in"), ("print('Desculpe, não consigo.')", "sem uma aula")):
            os.environ["EXPLAIN_IT_AI"] = str(self.program("fake-ai", code))
            result, out, err = self.explain("cache", "--no-open")
            self.assertEqual((result, out), (1, ""))
            self.assertIn(words, err)
        os.environ["EXPLAIN_IT_AI"] = "no-such-ai"
        self.assertIn('"no-such-ai" não foi encontrada', self.explain("cache", "--no-open")[2])
        os.environ["EXPLAIN_IT_AI"] = str(self.program("fake-ai", "import time; time.sleep(30)"))
        started = time.monotonic()
        with mock.patch.object(ai, "TIMEOUT", 2):
            self.assertIn("demorou demais", self.explain("cache", "--no-open")[2])
        self.assertLess(time.monotonic() - started, 15)  # nothing it started is left running

    def test_material_goes_in_as_data_and_turns_the_web_off(self):
        note = self.dir / "note.md"
        note.write_text("Trocamos o banco de dados.", encoding="utf-8")
        self.fake_ai(answer(GOOD))
        self.assertEqual(self.explain("O que mudou?", "--context", str(note), "--no-open")[0], 0)
        self.assertIn("<material>\nTrocamos o banco de dados.\n</material>", self.requests()[0])
        self.assertNotIn("WebSearch", " ".join(ai.command_for("claude", web=False)))
        self.assertIn("WebSearch", " ".join(ai.command_for("claude", web=True)))
        self.assertIsNone(cli.find_ready("O que mudou?", "medium"))  # material makes it another lesson

    def test_ai_commands_with_paths(self):
        path = self.program("my ai", "")
        self.assertEqual(ai.command_for(str(path), True), [str(path)])
        self.assertEqual(ai.command_for(["my-ai", "--quiet"], True), ["my-ai", "--quiet"])
        self.assertEqual(ai.command_for("my-ai --quiet", True), ["my-ai", "--quiet"])

    def test_a_file_in_use_is_replaced_when_free(self):
        a, b, real, calls = self.dir / "a", self.dir / "b", os.replace, []
        a.write_text("new")

        def busy(source, target):
            calls.append(1)
            if len(calls) < 3:
                raise PermissionError
            return real(source, target)

        with mock.patch.object(cli.os, "replace", busy):
            cli.replace(a, b)
        self.assertEqual((b.read_text(), len(calls)), ("new", 3))

    def test_awkward_questions(self):
        self.assertEqual(cli.slug("../../etc/passwd"), "etc-passwd")
        self.assertTrue(cli.slug("これは何？"))
        self.assertNotEqual(cli.slug("a" * 80), cli.slug("a" * 81))
        page = status_page("writing", "<script>alert(1)</script>", "pt-BR", time.time())
        self.assertNotIn("<script>alert", page)
        with self.assertRaises(ValueError):
            build("lesson({title:'</script>'})")

    def test_request_matches_each_size(self):
        self.assertIn("5 to 7 screens, counting 1 question", request.new_lesson("x", "short"))
        self.assertIn("The other 2 come earlier", request.new_lesson("x", "medium"))
        self.assertIn("The last 3 screen(s)", request.new_lesson("x", "full"))


@unittest.skipUnless(HAS_BROWSER, "needs requirements-dev.txt")
class Checks(Base):
    def found(self, old, new):
        self.assertEqual(GOOD.count(old), 1, old)
        path = self.dir / "index.html"
        path.write_text(build(GOOD.replace(old, new)), encoding="utf-8")
        return "\n".join(check.check_lesson(path, "medium"))

    def test_each_defect_is_found(self):
        cases = [
            ("text(120, 480, 'seu celular', 30)", "text(20, 480, 'seu celular', 30)", "text cut off"),
            ("text(368, 205, 'foto', 32)", "text(368, 205, 'foto', 12)", "text too small"),
            ("text(368, 205, 'foto', 32)", "text(368, 205, 'foto', 32) + text(370, 208, 'outra', 32)", "on top of each other"),
            ("'cópia vale', 34, ON", "'cópia vale por muito tempo mesmo', 34, ON", "wider than its box"),
            ("'cópia vale', 34, ON", "'cópia vale', 34, TWO", "hard to read"),
            ("text(240, 417, 'cópia vale', 34, ON)", "text(240, 417, 'cópia vale', 34, ON) + box(30, 370, 420, 70, SOFT)", "hidden behind"),
            ("place(130, 485, icon.trash, 1.1)", "place(130, 485, icon.dustbin, 1.1)", "does not exist"),
            ("still(server(590, 230));", "still(sever(590, 230));", "sever is not defined"),
            ("still(server(590, 230));", "document.title = 'x';", "script error"),
            ("review: 'no-cache'", "review: 'nowhere'", "must review the id of an earlier frame"),
            ("size: 'medium'", "size: 'full'", "'medium' was asked for"),
            ("id: 'hit',\n      part: PART_1,", "id: 'miss',\n      part: PART_1,", "its own id"),
        ]
        for old, new, words in cases:
            with self.subTest(words):
                self.assertIn(words, self.found(old, new))

    def test_broken_content_is_explained_to_the_learner(self):
        from playwright.sync_api import sync_playwright

        path = self.dir / "index.html"
        with sync_playwright() as p:
            page = p.chromium.launch().new_page()
            for content in ("lesson({screens: [", "sever();"):  # does not even parse; stops before starting
                path.write_text(build(content), encoding="utf-8")
                page.goto(path.as_uri())
                self.assertIn("Esta aula veio com defeito", page.inner_text("main"))
            # One bad drawing does not stop the rest of the lesson
            path.write_text(build(GOOD.replace("still(server(590, 230));", "still(sever());")), encoding="utf-8")
            page.goto(path.as_uri())
            page.click("#nx")
            self.assertEqual(page.inner_text("#tt"), "Sem cache: buscar toda vez")

    def test_examples_match_the_template_and_pass(self):
        for name, lang in (("api-vs-mcp", "pt-BR"), ("api-vs-mcp-short", "en")):
            folder = ROOT / "examples" / name
            self.assertEqual((folder / "index.html").read_text(encoding="utf-8"), build((folder / "content.js").read_text(encoding="utf-8"), lang))
            self.assertEqual(check.check_lesson(folder / "index.html"), [])


class SmallWindow(Base):
    def test_real_window(self):
        if not box.has_tk():
            self.skipTest("no tkinter or no screen")
        words, wait = box.interface_text("pt-BR", "command"), window_tk.show

        def person(text, *keys):
            def show(root, focus):
                def act():
                    focus.focus_force()
                    if text:
                        focus.insert(0, text)
                    for key in keys:
                        root.event_generate(key)
                root.after(400, act)
                wait(root, focus)
            return mock.patch.object(window_tk, "show", show)

        with person("  O que é  cache? ", "<Return>"):
            self.assertEqual(window_tk.ask_question(words), ("O que é cache?", "medium"))
        with person("O que é cache?", "<Escape>"):
            self.assertEqual(window_tk.ask_question(words), ())
        with person("", "<Return>"):
            self.assertEqual(window_tk.ask_ready(words), "open")
        with person("", "<Escape>"):
            self.assertEqual(window_tk.ask_ready(words), "")

    def answers(self, *replies):
        self.fake_ai(answer(GOOD))
        for patch in (mock.patch.object(box, "SYSTEM_PYTHON", "/no-gtk-here"), mock.patch.object(box, "has_tk", lambda: False)):
            patch.start()
            self.addCleanup(patch.stop)
        (self.dir / "replies.json").write_text(json.dumps(replies), encoding="utf-8")
        self.program("zenity", f"""
import json, pathlib, sys
d = pathlib.Path({str(self.dir)!r})
n = len(list(d.glob("zenity-*")))
(d / f"zenity-{{n}}").write_text("\\n".join(sys.argv[1:]), encoding="utf-8")
code, out = json.loads((d / "replies.json").read_text(encoding="utf-8"))[n]
print(out)
sys.exit(code)
""")

    @LINUX_ONLY
    def test_question_and_size(self):
        self.answers([0, "O que é cache?\x1fMédia (10 a 14 telas)"], [0, "O que é cache?\x1f "], [0, ""], [0, "O que é cache?\x1f"], [1, "Criar outra"], [0, "cache\x1f"], [0, "cache\x1f"], [1, ""])
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(box.run(), 0)
            self.assertEqual(len(self.requests()), 1)
            box.run()  # exists, "Abrir": opens at once
            self.assertEqual((len(self.requests()), len(self.opened)), (1, 2))
            box.run()  # exists, "Criar outra"
            self.assertEqual(len(self.requests()), 2)
            box.run()  # another question
            box.run()  # exists, closed without choosing
            self.assertEqual((len(self.requests()), len(self.opened)), (3, 4))

    def test_tkinter_answer_is_used(self):
        self.fake_ai(answer(GOOD))
        picks = iter(["", "open", "new"])
        with mock.patch.object(box, "SYSTEM_PYTHON", "/no-gtk-here"), mock.patch.object(box, "has_tk", lambda: True), \
                mock.patch.object(window_tk, "ask_question", lambda _: ("O que é cache?", "medium")), \
                mock.patch.object(window_tk, "ask_ready", lambda _: next(picks)), contextlib.redirect_stderr(io.StringIO()):
            seen = []
            for _ in range(4):
                self.assertEqual(box.run(), 0)
                seen.append((len(self.requests()), len(self.opened)))
        self.assertEqual(seen, [(1, 1), (1, 1), (1, 2), (2, 3)])  # made, gave up, opened, made another

    @LINUX_ONLY
    def test_window_answer_is_used(self):
        self.answers()
        python = self.program("system-python", "import json, sys; json.load(sys.stdin); print(json.dumps({'question': 'O que é cache?', 'size': 'medium'}))")
        with mock.patch.object(box, "SYSTEM_PYTHON", str(python)), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual((box.run(), len(self.requests()), len(self.opened)), (0, 1, 1))

    @LINUX_ONLY
    def test_cancel_and_empty_do_nothing(self):
        self.answers([1, ""], [0, "   \x1f"])
        self.assertEqual((box.run(), box.run(), self.requests(), self.opened), (0, 0, [], []))


class Desktop(Base):
    def test_windows_command_file(self):
        home = str(ROOT.parent)
        with mock.patch.dict(os.environ, {"USERPROFILE": home}):
            text = setup_windows.command_file(ROOT / "python.exe")
        self.assertIn(f'set "PYTHONPATH=%USERPROFILE%{os.sep}{ROOT.name}"', text)
        self.assertNotIn(home, text)

    @LINUX_ONLY
    def test_shortcut_keeps_the_others(self):
        self.program("gsettings", f"""
import json, pathlib, sys
f = pathlib.Path({str(self.dir / "settings.json")!r})
s = json.loads(f.read_text()) if f.is_file() else {{"custom-keybindings": "['/other/']"}}
if sys.argv[1] == "get": print(s[sys.argv[3]])
else:
    s[sys.argv[3]] = sys.argv[4]; f.write_text(json.dumps(s))
""")
        self.assertTrue(desktop.add_shortcut("/x/explain", "<Ctrl><Alt>e"))
        self.assertTrue(desktop.add_shortcut("/x/explain", "<Super>e"))
        saved = json.loads((self.dir / "settings.json").read_text())
        self.assertEqual(saved["custom-keybindings"], str(["/other/", desktop.PATH]))
        self.assertEqual((saved["binding"], saved["command"]), ("<Super>e", "/x/explain --box"))
        self.program("gsettings", "import sys; sys.exit(1)")
        self.assertFalse(desktop.add_shortcut("/x/explain", "<Super>e"))
        self.assertIn('Exec="/x/explain" --box', desktop.add_menu_entry("/x/explain").read_text())


if __name__ == "__main__":
    unittest.main()
