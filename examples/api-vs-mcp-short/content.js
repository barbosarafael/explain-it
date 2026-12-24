// Pieces this lesson reuses
const PART_1 = 'Technical part';
const PART_3 = 'Practical example';
const eventCard = (x, y, h) =>
  box(x - 112, y - 55, 224, 110, SOFT, 14) + text(x, y - 6, 'Dentist', 38) + text(x, y + 36, h, 31);
const threeByThree = () =>
  [100, 270, 440]
    .map((y, i) => place(85, y, icon.ai, 1.05) + place(615, y, icon[['calendar', 'mail', 'pin'][i]], 1.05))
    .join('') +
  text(90, 32, 'AI apps', 30) +
  text(615, 32, 'Systems', 30);

lesson({
  size: 'short',
  title: 'API or MCP? Short version',
  done: 'You got the difference.',
  screens: [
    {
      id: 'api',
      part: PART_1,
      title: 'API',
      text: 'An API is the front door of a system. A program sends a request and gets a response.',
      draw: () => {
        still(labeled('phone', 90, 250, 'Program', 1.5) + labeled('calendar', 610, 250, 'Calendar', 1.5));
        appear(
          0.3,
          place(
            350,
            240,
            box(-95, -190, 190, 370, ONE, 14) +
              box(-75, -120, 150, 300, INK, 6) +
              text(0, -138, 'API', 46, ON) +
              `<path d="M-75-120L-36-94V206L-75 180z" fill="${SOFT}"/>`,
          ),
        );
        travel(1.2, [90, 250], [610, 250], pill(0, 0, 180, 'request', ONE, ON));
        appear(2.3, arrow(130, 490, 300, 490, ONE) + text(215, 535, 'request'));
        travel(2.9, [610, 250], [90, 250], pill(0, 0, 200, 'response'));
        appear(4, arrow(570, 490, 400, 490) + text(485, 535, 'response'));
      },
    },
    {
      id: 'problem',
      part: PART_1,
      title: 'The problem: every API is different',
      text: 'Each API has its own addresses and rules. Without a standard, every AI app needs a link to every system.',
      draw: () => {
        still(threeByThree());
        let n = 0;
        for (const a of [100, 270, 440])
          for (const b of [100, 270, 440]) appear(0.5 + 0.3 * n++, line(150, a, 545, b, ONE));
        appear(3.4, pill(350, 528, 250, '9 links', ONE, ON));
      },
    },
    {
      id: 'mcp',
      part: PART_1,
      title: 'MCP: one standard',
      text: 'MCP is an open standard that links AI apps to systems. Each side adapts only once.',
      draw: () => {
        still(threeByThree());
        appear(0.5, box(275, 55, 150, 430, TWO, 20) + text(350, 288, 'MCP', 54, ON));
        [100, 270, 440].forEach((y, i) => {
          appear(1.2 + i * 0.3, line(150, y, 262, y, TWO));
          appear(2.1 + i * 0.3, line(438, y, 545, y, TWO));
        });
        appear(3.2, pill(350, 528, 250, '6 links', TWO, ON));
      },
    },
    {
      id: 'in-practice',
      part: PART_3,
      title: 'In practice',
      text: 'You ask in plain English, with no code. The AI reaches the calendar API through MCP.',
      draw: () => {
        still(box(16, 4, 668, 70, INK, 20) + text(350, 51, '“Book the dentist, Friday at 10 am”', 35, PAPER));
        appear(0.4, arrow(100, 90, 100, 140, TWO) + labeled('ai', 100, 225, 'AI', 1.4));
        appear(1.2, arrow(180, 225, 235, 225, TWO) + place(325, 225, badge('MCP', TWO, 108), 1.4));
        appear(2, arrow(415, 225, 470, 225, TWO) + place(550, 225, badge('API'), 1.5));
        appear(2.8, arrow(550, 310, 550, 375, ONE) + place(550, 450, icon.calendar, 1.4));
        appear(3.4, arrow(470, 450, 400, 450, ONE) + eventCard(270, 450, 'Fri, 10 am'));
      },
    },
    {
      id: 'side-by-side',
      part: PART_3,
      title: 'Side by side',
      text: 'With an API, the programmer writes the request in code. With MCP, the AI picks the action on the spot.',
      draw: () => {
        appear(
          0.4,
          box(16, 10, 326, 400, ONE, 24) +
            text(179, 78, 'API', 58, ON) +
            box(54, 100, 250, 180, PAPER, 20) +
            place(179, 190, icon.developer, 1.45) +
            text(179, 332, 'programmer', 36, ON) +
            text(179, 378, 'writes the request', 33, ON),
        );
        appear(
          1.6,
          box(358, 10, 326, 400, TWO, 24) +
            text(521, 78, 'MCP', 58, ON) +
            box(396, 100, 250, 180, PAPER, 20) +
            place(521, 194, icon.ai, 1.45) +
            text(521, 332, 'AI', 36, ON) +
            text(521, 378, 'picks the action', 33, ON),
        );
        appear(
          2.8,
          box(16, 430, 668, 115, SOFT, 22) +
            place(110, 488, icon.calendar, 0.95) +
            text(400, 502, 'the same event', 46),
        );
      },
    },
    {
      id: 'final-1',
      final: true,
      question: 'You ask this to an AI app with MCP. Who picks the action?',
      height: 150,
      draw: () =>
        place(70, 75, icon.person, 1.15) +
        box(150, 18, 400, 114, SOFT, 22) +
        text(350, 66, '“Where is my', 34) +
        text(350, 108, 'package?”', 34) +
        place(635, 75, icon.package, 1),
      options: [
        {
          label: 'The programmer',
          why: 'They write the request when using the API directly in code.',
          review: 'side-by-side',
        },
        {
          label: 'The system',
          why: 'The system does what it is asked, but does not pick the action.',
          review: 'mcp',
        },
        { label: 'The AI', why: 'It understands your request and picks the right action.', right: true },
      ],
    },
  ],
});
