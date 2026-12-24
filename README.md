# explain-it

Turns a question into a short, visual and interactive HTML lesson. Works with any AI tool that can read and write files.

![How it works in four steps: ask "API or MCP?", pick the short size, apply the method, then learn through six screens that end in a question.](docs/demo.gif)

To try this lesson yourself, download the repository and open `examples/api-vs-mcp-short/index.html` in a browser.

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
| `examples/api-vs-mcp/` | The approved full lesson, in PT-BR, used as the quality bar |
| `examples/api-vs-mcp-short/` | The short lesson shown above, in English |
| `tests/test_lesson.py` | Opens a lesson in 12 screen sizes and looks for defects |

## Status

Stage 1 is done. There is no template separate from the content yet: that is stage 2.
