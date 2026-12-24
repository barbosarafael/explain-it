# Instructions for AI agents

This repository creates visual HTML lessons. These instructions apply to any AI tool.

`CLAUDE.md` and `GEMINI.md` only point here. Change the rules in this file, never in those.

## Language

- **Repository in English:** file names, code, comments, docs, test messages and commit messages.
- **Output in PT-BR by default:** everything the learner sees in a lesson, and every reply to the user.
- If the user asks for a lesson in another language, use that language for that lesson only.

## Creating a lesson

If the `explain` command is installed and signed in to an AI, `explain "question"` does everything below. When you are the AI writing the lesson yourself:

1. Read `METHOD.md` and `template/KIT.md` before creating or changing a lesson.
2. If the request gives no size, use **medium**. Map the user's words: "curta" → `short`, "média" → `medium`, "completa" → `full`.
3. In a conversation, the **full** size needs an approved plan before building. Lessons made by the `explain` command never stop for approval.
4. Use `examples/api-vs-mcp/content.js` as the bar for structure, look and quality. For the short size, also see `examples/api-vs-mcp-short/content.js`. It is in English only for the README demo; lessons still default to PT-BR.
5. Write only `lessons/<topic>/content.js`. Layout, navigation and quiz come from the template: never copy them into a lesson.
6. Build it with `python -m explain_it.build lessons/<topic>/content.js`, then, if `requirements-dev.txt` is installed, run `python -m explain_it.check lessons/<topic>/index.html`. If you cannot run code, say so and hand the commands to the user.

`lessons/` is not committed: lessons may hold private material, and this repository is public.

## Changing the project

- After changing the template or an example, rebuild both examples (`--lang en` for the short one).
- Run `pip install -r requirements-dev.txt`, `playwright install chromium` and `python -m unittest discover tests` before committing.
- The `explain` command must run with Python alone: no packages and no downloads for the user.

## Working with the user

- They decide the product. Technical choices are yours.
- Keep replies short and direct, with an example or a table when it helps.
- Ask at most one question at a time, with your recommendation.
- When they are discussing an idea, build nothing until they ask.

## Current scope

Work only on the current stage of `ROADMAP.md`. Do not start backlog items early.
