# explain-it

Turns a question into a short, visual and interactive HTML lesson. Works with any AI tool that can read and write files.

![How it works: ask anything, pick a size, apply the method, then learn screen by screen. A missed question sends you back to review the screen.](docs/process.png)

## See it working

![A lesson in action: a drawing builds up, then a question is missed, explained and answered right.](docs/lesson.gif)

To try the whole lesson, download the repository and open `examples/api-vs-mcp/index.html` in a browser.

## How to ask

Open this repository in your AI tool and ask in any language. Lessons come out in PT-BR by default.

| You write | You get |
|---|---|
| `Crie uma aula sobre dark mode` | Medium version (default) |
| `Crie uma aula curta sobre endpoint` | Short version |
| `Crie uma aula completa sobre banco de dados` | A plan to approve, then the full version |

If your tool does not load the instructions by itself, start with: `Read AGENTS.md and follow it`.

## What is here

| File | Purpose |
|---|---|
| `AGENTS.md` | Instructions for any AI tool |
| `CLAUDE.md`, `GEMINI.md` | One-line pointers to `AGENTS.md` |
| `METHOD.md` | The rules of a good lesson |
| `ROADMAP.md` | Project stages and backlog |
| `examples/api-vs-mcp/` | The approved lesson, used as the quality bar |
| `tests/test_lesson.py` | Opens a lesson in 12 screen sizes and looks for defects |

## Status

Stage 1 is done. There is no template separate from the content yet: that is stage 2.
