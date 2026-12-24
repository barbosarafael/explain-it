# Method

**Audience:** a beginner in the topic and a very visual person, who loses attention fast but wants real technical depth.

**Language:** lesson text is in PT-BR by default. Sample sentences below stay in Portuguese because they show how a lesson should sound.

## 1. Sizes

| | `short` | `medium` (default) | `full` |
|---|---|---|---|
| Screens, questions included | 5 to 7 | 10 to 14 | 20 to 24 |
| Questions | 1 | 3 | 5 |
| Plan approved first | No | No | Only when asked in a conversation |
| Use it for | A single concept | An idea with parts, or a simple comparison | Two subjects compared in depth |
| Example | "O que é um endpoint?" | "O que é dark mode?" | "API ou MCP?" |

**Where the questions go**

| | `short` | `medium` | `full` |
|---|---|---|---|
| Middle of the technical part | – | 1 | 1 |
| Complete the example | – | 1 | 1 |
| At the end | 1 | 1 | 3 |

`full` was proven with the API vs MCP lesson. `short` and `medium` will be confirmed in stage 3.

## 2. Lesson order

No hook at the opening. Always in this order:

1. **Technical part:** start by saying what each concept is.
2. **Practical example:** a real everyday situation.
3. **Final questions.**

- Use the same example from start to finish, already in the technical part.
- Show the main concepts side by side before the final questions.
- Never go past 9 frames in a row without asking for an answer.

## 3. Each frame

- One idea only, with at most 2 new terms.
- Title, drawing and **at most 2 short sentences**. The frame must make sense on its own.
- Use the real technical name (GET, POST, header) and explain it in a few words. Do not stay vague.
- The sentence explains; the drawing shows. The drawing holds only the term and short labels.
- Build it up: a central piece stays on screen and grows with each frame.
- To compare, change one thing only and keep the rest the same.

| Good | Bad |
|---|---|
| "GET busca dados. Não muda nada no servidor." | "Existem vários métodos, cada um com uma finalidade." |

## 4. Navigation

- An HTML page in animated frames, with no voice and no presenter.
- Only the Back and Next buttons ("Voltar" and "Avançar"). No progress bar, no screen menu.
- A small button replays the animation.
- When the animation ends, the drawing stays complete and waits for the learner to move on.

## 5. Look

- Large, recognisable drawings, with arrows and motion that show the process. Nothing decorative.
- Each colour has a fixed meaning. In the example, wine is API and teal is MCP.
- Light, warm background, large type, high contrast. Dark mode must work too.
- No text cut off, overlapping or touching another element.
- Everything fits without scrolling, including in short side panels.

## 6. Questions

- Easy, written, with 3 short options and a drawing in the question.
- Each wrong option stands for a common confusion about the topic.
- No icon, colour or wording may hint at the answer.
- At least one final question uses a new situation, outside the lesson's example.
- **Complete the example:** show it finished, then ask for one part of it with a different detail.

**What each answer shows**

| Answer | On screen |
|---|---|
| Right | A one-sentence confirmation |
| 1st miss | Only why it is wrong, a button to review the frame, and another try |
| 2nd miss | Why it is wrong, and the right answer |

- Reviewing a frame always returns the learner to the question.
- The result counts only final questions answered right on the first try.
- The learner can redo only the missing ones, with the options in a different order.

**Layout:** on wide screens, drawing on the left and options on the right. On phones, everything stacked. The room for the feedback is reserved, so nothing moves.

## 7. Facts

- Search official sources for what may have changed in the topic. If you have no web access, say so and list what was not checked.
- Check the technical facts before delivering.
- If something was simplified, say what.

## 8. Before delivering

- [ ] Every frame has at most 2 sentences
- [ ] The number of screens and questions matches the chosen size
- [ ] When the checks are available: they passed in every screen size
- [ ] In a conversation: the screens were looked at one by one, not only checked
- [ ] The questions were answered both right and wrong
- [ ] What was not verified was stated honestly

## 9. Where the rules come from

The method combines what was adjusted while making the example lesson with ideas from the [Education Agent Skills Library](https://github.com/GarethManning/education-agent-skills) by Gareth Manning (CC BY-SA 4.0). The library is optional and works with several AI tools. These are the parts that apply here, installed or read straight from its repository:

| Moment | Library skills |
|---|---|
| Creating | cognitive-load-analyser, dual-coding-designer, variation-theory-task-designer, hinge-question-designer, digital-worked-example-sequence, transfer-bridge |
| Reviewing | assessment-validity-checker, checking-for-understanding-protocol-designer, udl-lesson-auditor |
