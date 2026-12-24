# Instructions for AI agents

This repository creates visual HTML lessons. These instructions apply to any AI tool.

`CLAUDE.md` and `GEMINI.md` only point here. Change the rules in this file, never in those.

## Language

- **Repository in English:** file names, code, comments, docs, test messages and commit messages.
- **Output in PT-BR by default:** everything the learner sees in a lesson, and every reply to the user.
- If the user asks for a lesson in another language, use that language for that lesson only.

## Creating a lesson

1. Read `METHOD.md` before creating or changing a lesson.
2. If the request gives no size, use **medium**. Map the user's words: "curta" → `short`, "média" → `medium`, "completa" → `full`.
3. Only the **full** size needs an approved plan before building.
4. Use `examples/api-vs-mcp/` as the bar for structure, look and quality. For the short size, also see `examples/api-vs-mcp-short/`. It is in English only for the README demo; lessons still default to PT-BR.
5. Save each new lesson in `lessons/<topic>/index.html`.
6. Before delivering, run `python tests/test_lesson.py lessons/<topic>/index.html`. If you cannot run code, say so and hand the command to the user.
7. The lesson must be a single HTML file that opens in any browser, with no build step.

## Working with the user

- They decide the product. Technical choices are yours.
- Keep replies short and direct, with an example or a table when it helps.
- Ask at most one question at a time, with your recommendation.
- When they are discussing an idea, build nothing until they ask.

## Current scope

Work only on the current stage of `ROADMAP.md`. Do not start backlog items early.
