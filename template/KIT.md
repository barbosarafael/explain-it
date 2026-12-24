# Writing a lesson's content

A lesson is one `content.js` file. The template (`template/page.html`) supplies the layout, navigation, quiz and drawing kit. Never repeat any of that in the content.

```js
// Optional helpers this lesson reuses
const PART_1 = 'Parte técnica';

lesson({
  size: 'short', // short, medium or full
  title: 'O que é cache?', // browser tab
  done: 'Você pegou a ideia.', // shown when every final question is right on the first try
  screens: [/* frames and questions, in order */],
});
```

## A frame

```js
{
  id: 'cache',            // unique, used by questions to point back here
  part: PART_1,           // small label above the stage
  title: 'Cache',         // up to 45 characters
  text: 'One or two short sentences.', // up to 125 characters in total
  draw: () => {
    still(...);           // on screen from the start
    appear(0.5, ...);     // fades in at 0.5 s and stays
    travel(1.2, [90, 250], [610, 250], ...); // moves from one point to another, then vanishes
  },
}
```

Finish the animation within about 4 seconds. A `travel` leaves nothing behind, so also `appear` something that keeps the idea in the finished drawing.

## A question

```js
{
  id: 'final-1',
  final: true,            // leave it out for questions in the middle, and give them a `part` instead
  question: 'Up to 90 characters?',
  height: 190,            // height of the drawing area, 150 to 420; the width is always 700
  draw: (done) => ...,    // returns the drawing; `done` is true once answered
  options: [              // always 3, exactly one `right`
    { label: 'Short text', why: 'Why this is wrong.', review: 'cache' }, // id of an earlier frame
    { label: 'Short text', why: 'Why this is right.', right: true },
    { label: 'Short text', why: 'Why this is wrong.', review: 'server' },
  ],
}
```

- Vary the position of the right option.
- `why` of a wrong option must not give the right answer away. The page adds "Not yet" and "Try again" by itself.
- `label` may use `<code>`. Add `inline: true` for very short labels, such as `GET`.
- To ask the learner to complete the example, draw a `?` where the missing part goes and fill it in when `done`.

## The drawing area

- Frames: 700 wide × 560 high, origin at the top left. Keep everything between 10 and 690 across, and 10 and 550 down.
- Question drawings: 700 wide × `height` high.

## Kit

Every function returns a piece of SVG text; join pieces with `+`.

| Function | Draws |
|---|---|
| `text(x, y, words, size = 30, color = INK, anchor = 'middle')` | Words. `y` is the baseline |
| `code(x, y, words, size = 30, color = PAPER, anchor = 'start')` | Monospaced words. Each character is about 0.6 × size wide |
| `box(x, y, w, h, color, radius = 16)` | A filled rectangle; `x`, `y` is its top left corner |
| `pill(x, y, w, words, color = INK, ink = PAPER, size = 32)` | A 60-high label centred on `x`, `y` |
| `arrow(x1, y1, x2, y2, color = INK)` | An arrow |
| `line(x1, y1, x2, y2, color = INK)` | A line |
| `place(x, y, piece, scale = 1)` | Moves and scales a piece. Icons and badges are centred on their point |
| `labeled(iconName, x, y, label, scale = 1, size = 30)` | An icon with its name below |
| `badge(words, color = ONE, w = 92)` | A square tag for an acronym, 92 high. Use inside `place` |
| `unknown(x, y)` | A dashed circle with a question mark |
| `plus(x, y, scale = 1)` | A plus sign in a circle |

**Icons**, about 96 × 96, used as `icon.server`:
phone, server, calendar, mail, pin, ai, person, developer, key, bolt, book, note, eye, trash, package, browser, database, cloud, lock, clock, gear, folder, chat, sun, moon, search, cart, house, laptop, chart, check, cross, warning.

Raw SVG works too, for anything the kit lacks. Draw original, simple shapes. Never draw logos, brands or known characters.

**Colours:** use only these, so that light and dark themes both work.

| Name | Use |
|---|---|
| `ONE` (wine) | The first concept, always the same one |
| `TWO` (teal) | The second concept, always the same one |
| `INK`, `PAPER` | Neutral dark and light. Text on `INK` is `PAPER` |
| `SOFT` | Quiet background. Text on it is `INK` |
| `ON` | Text on `ONE` or `TWO` |

## Sizes that work

- Text in drawings: 28 or more. Labels of 1 to 3 words.
- Bold text is about 0.56 × size wide per character: 'Calendar' at 30 is about 135 wide. Check that it fits its box with 12 to spare on each side.
- Two cards side by side: `box(16, y, 326, h, …)` and `box(358, y, 326, h, …)`.
- Fill the area with 2 to 5 large elements rather than many small ones.
