# Roadmap

```
1. Repo base  →  2. Engine  →  3. Proof with another topic  →  Backlog
```

## Stages

### 1. Repo base (done)

- [x] Method written down
- [x] Three sizes defined
- [x] API vs MCP lesson as the example
- [x] Backlog recorded
- [x] Short version of the same lesson, shown in the README demo
- [x] Instructions that work with any AI tool

**Done when:** every approved rule is in the repo.

### 2. Engine

From a question to a lesson, without opening an AI tool.

- [x] Template: layout separate from content; both examples rebuilt from it with no visual change
- [x] Command: `explain "question"` creates and opens the lesson
- [x] Checks: content, drawings, quiz and layout; the AI fixes what they find, and a broken lesson is never shown
- [x] Small window with a keyboard shortcut
- [x] Windows and Linux, both tested on every change
- [ ] Trial on the user's computer, with a real AI and 3 real questions

**Done when:** the 3 lessons open and make sense. Also measure how long each one takes.

### 3. Proof with another topic

- [ ] Create the dark mode vs light mode lesson in the medium size
- [ ] Create the same lesson in the short and full sizes
- [ ] Adjust the method with what we learn

**Done when:** the user understands each version and nothing breaks on screen.

Dark mode vs light mode is a suggested topic and may change.

## Backlog

Do not start before stage 3 is done.

| Item | What it is | What we know |
|---|---|---|
| Second Brain | An "Explicar" button next to its question field | It calls `explain`, and may send a note with `--context` |
| Romeu | "Explicar a feature" button on each delivery | It calls `explain` with the delivery record in `--context` |
| API | A door for projects on other computers | Only worth it when the projects move to the cloud; it would wrap the same command |
| MCP | A door for AI chats | A thin layer over the same command |

## Decisions

| Date | Decision |
|---|---|
| 2026-12-24 | Project name: explain-it |
| 2026-12-24 | New repository, separate from Second Brain and Romeu |
| 2026-12-24 | Three sizes; medium is the default |
| 2026-12-24 | No voice; each frame explains itself |
| 2026-12-24 | Focus on stages 1 to 3; integrations stay in the backlog |
| 2026-12-24 | Repository in English; output in PT-BR by default |
| 2026-12-24 | Works with any AI tool: rules live in `AGENTS.md` |
| 2026-12-24 | Other programs use it through a command, not an API or MCP, while everything runs on one computer |
| 2026-12-24 | Lessons made by the command never wait for a plan to be approved |
| 2026-12-24 | Works on Windows and Linux with the same command |
| 2026-12-24 | README demo is one GIF of the four steps, all in English |
