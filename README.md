# explain-it

Turns a question into a short, visual and interactive HTML lesson.

```
"API ou MCP?"  →  method + size  →  HTML lesson
```

## How to ask

Open this repository in Claude Code and ask in any language. Lessons come out in PT-BR by default.

| You write | You get |
|---|---|
| `Crie uma aula sobre dark mode` | Medium version (default) |
| `Crie uma aula curta sobre endpoint` | Short version |
| `Crie uma aula completa sobre banco de dados` | A plan to approve, then the full version |

## What is here

| File | Purpose |
|---|---|
| `METHOD.md` | The rules of a good lesson |
| `ROADMAP.md` | Project stages and backlog |
| `CLAUDE.md` | Instructions for Claude Code |
| `examples/api-vs-mcp/` | The approved lesson, used as the quality bar |
| `tests/test_lesson.py` | Opens a lesson in 12 screen sizes and looks for defects |

## See the example lesson

Open `examples/api-vs-mcp/index.html` in a browser.

## Status

Stage 1 is done. There is no template separate from the content yet: that is stage 2.
