# explain-it

Turns a question into a short, visual and interactive HTML lesson. Works with any AI tool that can read and write files.

![How it works in four steps: ask "API or MCP?", pick the short size, apply the method, then learn through six screens that end in a question.](docs/demo.gif)

To try this lesson yourself, download the repository and open `examples/api-vs-mcp-short/index.html` in a browser.

## Install

You need Python 3.10 or newer, and Claude Code or Codex already signed in. The installer downloads nothing.

**Windows:** download the repository (**Code → Download ZIP**), extract it to a folder you will keep, and double-click `install.bat`.

**Linux:**

```bash
git clone https://github.com/barbosarafael/explain-it
cd explain-it
./install.sh
```

Do not move the folder afterwards. If you do, run the installer again.

## Ask

Press **Ctrl + Alt + E**, type your question and press Enter. The browser shows the progress and then the lesson.

If the shortcut does not respond, open **explain-it** from the Start menu or your app menu. On Windows, a new shortcut may only work after you sign out and in again. To pick another key, run the installer again:

| System | Example |
|---|---|
| Windows | `install.bat --shortcut "Ctrl+Shift+E"` |
| Linux | `./install.sh --shortcut "<Super><Shift>e"` |

From a terminal:

| You type | You get |
|---|---|
| `explain "O que é cache?"` | Medium lesson (default) |
| `explain "O que é cache?" --size curta` | Short lesson; `completa` gives the full one |
| `explain "O que mudou?" --context notes.md` | A lesson based only on that file |
| `explain "O que é cache?" --new` | Another lesson, keeping the first |

Lessons come out in PT-BR by default (`--lang en` for English) and stay in `lessons/`, on your computer only. Asking the same question again opens the lesson you already have.

## Call it from another program

```bash
explain "O que mudou no dark mode?" --context delivery.md --no-open
```

The path of the finished lesson goes to standard output. The exit code is 0 when it is ready and 1 when it is not, with the reason in standard error.

## Use another AI

The AI only receives a request and answers with the lesson's content. It never touches your files. Claude Code is the default. To change it, create the file `.config/explain-it/config.json` in your user folder:

```json
{ "ai": "codex" }
```

Any command that reads a request from standard input and prints the answer also works: `{ "ai": ["my-ai", "--quiet"] }`.

## How it works

```
question → AI writes content.js → template → lesson opens
```

Lessons open as the AI wrote them. If one comes out wrong, ask again and choose **Criar outra** (Create another).

| File | Purpose |
|---|---|
| `explain_it/` | The command and the small window |
| `template/` | Layout, navigation, quiz and drawing kit shared by every lesson |
| `METHOD.md` | The rules of a good lesson |
| `AGENTS.md` | Instructions for AI tools working in this repository |
| `CLAUDE.md`, `GEMINI.md` | One-line pointers to `AGENTS.md` |
| `ROADMAP.md` | Project stages and backlog |
| `examples/api-vs-mcp/` | The approved full lesson, in PT-BR, used as the quality bar |
| `examples/api-vs-mcp-short/` | The short lesson shown above, in English |
| `tests/` | Tests for changing the project, without a real AI. They need `requirements-dev.txt` |

## Status

The template, the command and the small window work on Windows and Linux with a simulated AI. Next: real questions with a real AI (see `ROADMAP.md`).
