// Pieces this lesson reuses
const PART_1 = 'Parte técnica: API';
const PART_2 = 'Parte técnica: MCP';
const PART_3 = 'Exemplo prático';
const SLOTS = {
  met: [36, 40, 166, 62],
  end: [214, 40, 450, 62],
  hea: [36, 114, 628, 62],
  bod: [36, 188, 628, 62],
};
const requestCard = (y = 0) =>
  place(
    0,
    y,
    box(16, 20, 668, 250, INK, 20) +
      Object.values(SLOTS)
        .map(([x, Y, w, h]) =>
          box(
            x,
            Y,
            w,
            h,
            'none',
            10,
            `stroke="${PAPER}" stroke-opacity=".35" stroke-width="3" stroke-dasharray="8 9"`,
          ),
        )
        .join(''),
  );
const slot = (k, s, on, y = 0) => {
  const [x, Y, w, h] = SLOTS[k];
  return place(
    0,
    y,
    box(x, Y, w, h, on ? ONE : INK, 10) +
      code(
        k == 'met' ? x + w / 2 : x + 18,
        Y + 42,
        s,
        k == 'met' ? 34 : k == 'end' ? 32 : k == 'hea' ? 30 : 27,
        on ? ON : PAPER,
        k == 'met' ? 'middle' : 'start',
      ),
  );
};
const HEADER = 'Authorization: Bearer a1b2c3';
const BODY = '{ "evento": "Dentista, sexta 10h" }';
const eventCard = (x, y, h) =>
  box(x - 112, y - 55, 224, 110, SOFT, 14) + text(x, y - 6, 'Dentista', 38) + text(x, y + 36, h, 31);
const hostBox = (y) =>
  box(16, y, 290, 240, SOFT, 22) +
  text(161, y + 50, 'Host', 38, TWO) +
  place(92, y + 145, icon.ai, 1.1) +
  box(160, y + 110, 130, 70, INK, 12) +
  text(225, y + 156, 'Client', 34, PAPER);
const serverBox = (y, s) =>
  box(394, y, 290, 240, TWO, 22) +
  text(539, y + 50, 'Server', 38, ON) +
  box(410, y + 72, 258, 148, PAPER, 12) +
  s;
const apiBelow = (y) => arrow(539, y + 250, 539, y + 290, ONE) + place(539, y + 356, badge('API'), 1.2);
const calendarBelow = (y) => arrow(470, y + 356, 245, y + 356, ONE) + place(165, y + 356, icon.calendar, 1.2);
const twoSides = () =>
  box(16, 16, 210, 80, INK, 16) +
  text(121, 68, 'Client', 36, PAPER) +
  box(474, 16, 210, 80, TWO, 16) +
  text(579, 68, 'Server', 36, ON);
const threeByThree = () =>
  [100, 270, 440]
    .map((y, i) => place(85, y, icon.ai, 1.05) + place(615, y, icon[['calendar', 'mail', 'pin'][i]], 1.05))
    .join('') +
  text(90, 32, 'Apps de IA', 30) +
  text(615, 32, 'Sistemas', 30);

lesson({
  size: 'full',
  title: 'API ou MCP? Aula visual',
  done: 'Você pegou a diferença.',
  screens: [
    {
      id: 'api',
      part: PART_1,
      title: 'API',
      text: 'A API é a porta de entrada de um sistema. O programa manda um pedido e recebe uma resposta.',
      draw: () => {
        still(labeled('phone', 90, 250, 'Programa', 1.5) + labeled('calendar', 610, 250, 'Agenda', 1.5));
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
        travel(1.2, [90, 250], [610, 250], pill(0, 0, 160, 'pedido', ONE, ON));
        appear(2.3, arrow(130, 490, 300, 490, ONE) + text(215, 535, 'pedido'));
        travel(2.9, [610, 250], [90, 250], pill(0, 0, 180, 'resposta'));
        appear(4, arrow(570, 490, 400, 490) + text(485, 535, 'resposta'));
      },
    },
    {
      id: 'endpoint',
      part: PART_1,
      title: 'Endpoint: o endereço',
      text: 'Todo pedido vai para um endereço, o endpoint. Aqui, /eventos leva aos eventos da agenda.',
      draw: () => {
        still(requestCard());
        appear(0.6, slot('end', '/eventos', 1));
        appear(
          1.4,
          arrow(521, 284, 521, 322, ONE) +
            box(358, 335, 326, 210, SOFT, 20) +
            code(521, 382, '/eventos', 34, INK, 'middle') +
            place(521, 449, icon.calendar, 0.95) +
            text(521, 528, 'eventos'),
        );
        appear(
          2.4,
          `<g opacity=".5">${box(16, 335, 326, 210, SOFT, 20) + code(179, 382, '/contatos', 34, INK, 'middle') + place(179, 449, icon.person, 0.9) + text(179, 528, 'outro endereço', 30)}</g>`,
        );
      },
    },
    {
      id: 'get-post',
      part: PART_1,
      title: 'Método: a ação',
      text: 'O método diz o que fazer. No mesmo endereço, GET busca e POST cria.',
      draw: () => {
        still(requestCard() + slot('end', '/eventos', 0));
        appear(
          0.5,
          box(16, 300, 326, 245, SOFT, 20) +
            code(179, 358, 'GET', 46, INK, 'middle') +
            place(105, 440, icon.calendar, 1.05) +
            arrow(170, 440, 226, 440) +
            place(282, 440, icon.eye, 0.85) +
            text(179, 528, 'busca', 32),
        );
        travel(0.9, [119, 71], [119, 330], code(0, 0, 'GET', 34, PAPER, 'middle'));
        appear(
          2.2,
          box(358, 300, 326, 245, ONE, 20) +
            code(521, 358, 'POST', 46, ON, 'middle') +
            place(
              435,
              440,
              `<path d="M0-32V32M-32 0H32" stroke="${ON}" stroke-width="14" stroke-linecap="round"/>`,
            ) +
            arrow(485, 440, 535, 440, ON) +
            box(555, 384, 112, 112, PAPER, 14) +
            place(611, 440, icon.calendar, 0.95) +
            text(480, 528, 'cria', 32, ON),
        );
        appear(3, slot('met', 'POST', 1));
      },
    },
    {
      id: 'patch-delete',
      part: PART_1,
      title: 'PATCH e DELETE',
      text: 'PATCH altera um evento que já existe. DELETE apaga o evento.',
      draw: () => {
        still(
          eventCard(128, 140, 'sexta, 9:00') +
            line(30, 285, 670, 285, SOFT) +
            eventCard(128, 430, 'sexta, 10:00'),
        );
        appear(
          0.6,
          pill(350, 95, 170, 'PATCH', ONE, ON, 36) +
            arrow(262, 155, 438, 155, ONE) +
            text(350, 208, 'altera', 34),
        );
        appear(
          1.4,
          box(460, 85, 224, 110, SOFT, 14) +
            text(572, 134, 'Dentista', 38) +
            box(474, 144, 196, 42, INK, 8) +
            text(572, 176, 'sexta, 10:00', 30, PAPER),
        );
        appear(
          2.6,
          pill(350, 385, 180, 'DELETE', ONE, ON, 36) +
            arrow(262, 445, 438, 445, ONE) +
            text(350, 498, 'apaga', 34),
        );
        appear(
          3.4,
          box(460, 375, 224, 110, 'none', 14, `stroke="${INK}" stroke-width="4" stroke-dasharray="9 10"`) +
            place(572, 430, icon.trash, 0.85),
        );
      },
    },
    {
      id: 'header',
      part: PART_1,
      title: 'Header: quem está pedindo',
      text: 'O header leva informações sobre o pedido. Aqui, leva a chave que prova quem você é.',
      draw: () => {
        still(requestCard() + slot('met', 'POST', 0) + slot('end', '/eventos', 0));
        appear(0.6, slot('hea', HEADER, 1));
        appear(
          1.6,
          arrow(350, 284, 350, 330, ONE) +
            box(16, 345, 668, 200, SOFT, 20) +
            place(170, 445, icon.key, 1.9) +
            text(470, 430, 'chave de acesso', 38) +
            text(470, 480, 'prova quem pede', 32),
        );
      },
    },
    {
      id: 'body',
      part: PART_1,
      title: 'Body: os dados',
      text: 'O body leva os dados do evento. Eles vão em JSON, um formato de texto que os sistemas entendem.',
      draw: () => {
        still(requestCard() + slot('met', 'POST', 0) + slot('end', '/eventos', 0) + slot('hea', HEADER, 0));
        appear(0.6, slot('bod', BODY, 1));
        appear(
          1.6,
          arrow(350, 284, 350, 330, ONE) +
            box(16, 345, 668, 200, SOFT, 20) +
            place(150, 445, icon.calendar, 1.5) +
            text(460, 435, 'Dentista', 46) +
            text(460, 490, 'sexta, 10h', 38),
        );
      },
    },
    {
      id: 'status',
      part: PART_1,
      title: 'Status: o resultado',
      text: 'A resposta traz um número, o status. Com a chave, 201: criado; sem ela, 401: não autorizado.',
      draw: () => {
        [
          [140, 1],
          [410, 0],
        ].forEach(([y, g], n) => {
          const t = 0.4 + n * 2.2;
          appear(
            t,
            box(16, y - 85, 290, 170, INK, 18) +
              code(161, y - 22, 'POST /eventos', 32, PAPER, 'middle') +
              (g
                ? place(161, y + 36, icon.key.replaceAll('--one', '--stage'), 0.8)
                : text(161, y + 48, 'sem chave', 32, PAPER)),
          );
          appear(t + 0.6, arrow(318, y, 362, y, ONE) + place(420, y, badge('API'), 1.05));
          appear(
            t + 1.3,
            arrow(478, y, 516, y, ONE) +
              (g
                ? box(528, y - 85, 158, 170, INK, 18) +
                  place(
                    607,
                    y - 38,
                    `<path d="M-24 2l16 16 32-38" fill="none" stroke="${PAPER}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>`,
                  ) +
                  code(607, y + 34, '201', 50, PAPER, 'middle') +
                  text(607, y + 68, 'criado', 28, PAPER)
                : box(
                    530,
                    y - 83,
                    154,
                    166,
                    'none',
                    18,
                    `stroke="${INK}" stroke-width="5" stroke-dasharray="10 10"`,
                  ) +
                  place(
                    607,
                    y - 38,
                    `<path d="M-17-17L17 17M17-17L-17 17" stroke="${INK}" stroke-width="11" stroke-linecap="round"/>`,
                  ) +
                  code(607, y + 34, '401', 50, INK, 'middle') +
                  text(607, y + 68, 'barrado', 28)),
          );
        });
      },
    },
    {
      id: 'check-post',
      part: 'Pausa: sua vez',
      question: 'Qual pedido cria um evento novo?',
      height: 190,
      draw: () =>
        labeled('phone', 90, 75, 'Programa', 1.2) +
        arrow(165, 85, 245, 85) +
        unknown(305, 85) +
        arrow(365, 85, 445, 85) +
        eventCard(570, 85, 'sexta, 10h'),
      options: [
        {
          label: '<code>GET /eventos</code>',
          why: 'GET só busca os eventos que já existem.',
          review: 'get-post',
        },
        { label: '<code>POST /eventos</code>', why: 'POST cria um evento novo.', right: true },
        {
          label: '<code>PATCH /eventos/7</code>',
          why: 'PATCH altera um evento que já existe.',
          review: 'patch-delete',
        },
      ],
    },
    {
      id: 'problem',
      part: PART_2,
      title: 'O problema: cada API é de um jeito',
      text: 'Cada API tem endereços e regras próprias. Sem um padrão, cada app de IA precisa de uma ligação para cada sistema.',
      draw: () => {
        still(threeByThree());
        let n = 0;
        for (const a of [100, 270, 440])
          for (const b of [100, 270, 440]) appear(0.5 + 0.3 * n++, line(150, a, 545, b, ONE));
        appear(3.4, pill(350, 528, 250, '9 ligações', ONE, ON));
      },
    },
    {
      id: 'mcp',
      part: PART_2,
      title: 'MCP: um padrão só',
      text: 'MCP é um padrão aberto para ligar apps de IA a sistemas. Cada lado se adapta uma única vez.',
      draw: () => {
        still(threeByThree());
        appear(0.5, box(275, 55, 150, 430, TWO, 20) + text(350, 288, 'MCP', 54, ON));
        [100, 270, 440].forEach((y, i) => {
          appear(1.2 + i * 0.3, line(150, y, 262, y, TWO));
          appear(2.1 + i * 0.3, line(438, y, 545, y, TWO));
        });
        appear(3.2, pill(350, 528, 250, '6 ligações', TWO, ON));
      },
    },
    {
      id: 'host-client',
      part: PART_2,
      title: 'Host e client',
      text: 'O host é o app de IA que você usa. Dentro dele, cada client cuida de uma conexão.',
      draw: () => {
        appear(
          0.4,
          box(16, 30, 450, 500, SOFT, 22) +
            text(241, 90, 'Host', 46, TWO) +
            place(125, 285, icon.ai, 1.4) +
            text(125, 395, 'app de IA', 30),
        );
        [
          [190, 'calendar'],
          [400, 'mail'],
        ].forEach(([y, k], i) => {
          appear(1.4 + i * 0.8, box(262, y - 42, 180, 84, INK, 14) + text(352, y + 13, 'Client', 38, PAPER));
          appear(1.8 + i * 0.8, arrow(452, y, 545, y, TWO) + place(618, y, icon[k], 1.15));
        });
      },
    },
    {
      id: 'server',
      part: PART_2,
      title: 'Server: a ponte',
      text: 'O server mostra à IA o que o sistema sabe fazer. Por trás, ele costuma chamar a API.',
      draw: () => {
        const y = 50;
        still(hostBox(y));
        appear(
          0.5,
          arrow(314, y + 130, 384, y + 130, TWO) +
            serverBox(y, text(539, y + 135, 'criar evento', 34) + text(539, y + 185, 'ver a semana', 34)),
        );
        appear(1.6, apiBelow(y));
        appear(2.3, calendarBelow(y));
      },
    },
    {
      id: 'tool-resource',
      part: PART_2,
      title: 'Tool e resource',
      text: 'Uma tool é uma ação que a IA pode executar. Um resource é um conteúdo que ela pode ler.',
      draw: () => {
        still(box(16, 10, 668, 66, TWO, 18) + text(350, 56, 'Server', 40, ON));
        appear(
          0.5,
          box(16, 92, 326, 455, SOFT, 20) +
            place(85, 160, icon.bolt, 0.95) +
            text(130, 177, 'Tool', 48, INK, 'start') +
            box(32, 235, 294, 66, INK, 12) +
            code(179, 279, 'criar_evento', 34, PAPER, 'middle'),
        );
        appear(
          1.3,
          plus(115, 405, 1, TWO, ON) + place(240, 405, icon.calendar, 1.15) + text(179, 515, 'faz algo'),
        );
        appear(
          2.4,
          box(358, 92, 326, 455, SOFT, 20) +
            place(422, 160, icon.book, 0.8) +
            text(474, 174, 'Resource', 42, INK, 'start') +
            box(374, 235, 294, 66, INK, 12) +
            code(521, 279, 'agenda://semana', 30, PAPER, 'middle'),
        );
        appear(
          3.2,
          ['seg  9:00', 'qua 18:00', 'sex 10:00']
            .map(
              (s, i) =>
                box(390, 318 + i * 52, 262, 44, PAPER, 8) + code(521, 350 + i * 52, s, 29, INK, 'middle'),
            )
            .join('') + text(521, 515, 'só leitura'),
        );
      },
    },
    {
      id: 'prompt',
      part: PART_2,
      title: 'Prompt',
      text: 'No MCP, um prompt é um modelo pronto de instrução. Você escolhe um, e a IA já sabe o que fazer.',
      draw: () => {
        still(labeled('person', 90, 75, 'você', 1));
        appear(
          0.5,
          arrow(160, 75, 215, 75) +
            box(230, 30, 454, 90, INK, 16) +
            code(457, 87, '/planejar_semana', 38, PAPER, 'middle'),
        );
        appear(
          1.5,
          arrow(457, 132, 457, 176, TWO) +
            box(16, 190, 668, 150, SOFT, 20) +
            place(85, 265, icon.note, 1) +
            text(150, 250, '“Leia minha agenda e ache', 36, INK, 'start') +
            text(150, 302, '3 horários livres”', 36, INK, 'start'),
        );
        appear(2.6, arrow(350, 352, 350, 394, TWO) + place(350, 470, icon.ai, 1.25));
      },
    },
    {
      id: 'tools-list',
      part: PART_2,
      title: 'tools/list: o que você oferece?',
      text: 'O client pergunta quais tools existem com tools/list. A resposta diz o que cada uma faz e quais dados ela pede.',
      draw: () => {
        still(twoSides());
        travel(0.4, [121, 150], [579, 150], pill(0, 0, 200, 'tools/list', INK));
        appear(1.5, arrow(60, 170, 640, 170, INK) + code(350, 150, 'tools/list', 34, INK, 'middle'));
        appear(2.3, arrow(640, 240, 60, 240, TWO) + text(350, 220, 'lista de tools', 32));
        ['criar_evento|pede: título, dia e hora', 'apagar_evento|pede: qual evento'].forEach((s, i) => {
          const [a, b] = s.split('|'),
            y = 270 + i * 140;
          appear(
            3 + i * 0.5,
            box(16, y, 668, 126, SOFT, 18) +
              place(75, y + 63, icon.bolt, 0.85) +
              code(130, y + 54, a, 36, INK) +
              text(130, y + 98, b, 31, INK, 'start'),
          );
        });
      },
    },
    {
      id: 'tools-call',
      part: PART_2,
      title: 'tools/call: faça isto',
      text: 'A IA escolhe a tool e preenche os dados. O client envia tudo com tools/call, em formato JSON-RPC.',
      draw: () => {
        still(twoSides());
        travel(0.4, [121, 150], [579, 150], pill(0, 0, 200, 'tools/call', INK));
        appear(1.5, arrow(60, 170, 640, 170, INK) + code(350, 150, 'tools/call', 34, INK, 'middle'));
        appear(2.2, box(16, 200, 668, 345, INK, 20));
        [
          ['{ "jsonrpc": "2.0",', 0],
          ['"method": "tools/call",', 1],
          ['"params": {', 1],
          ['"name": "criar_evento",', 2],
          ['"arguments": {"titulo":"Dentista",', 2],
          ['"dia":"sexta", "hora":"10h"}', 3],
          ['} }', 1],
        ].forEach(([s, n], i) =>
          appear(
            2.4 + i * 0.35,
            (i == 1 || i == 3 ? box(30 + n * 28, 208 + i * 47, s.length * 16.3 + 24, 42, TWO, 8) : '') +
              code(42 + n * 28, 239 + i * 47, s, 27, i == 1 || i == 3 ? ON : PAPER),
          ),
        );
      },
    },
    {
      id: 'only-api',
      part: PART_3,
      title: 'Só com API',
      text: 'O programador escreve o pedido inteiro no código. Método, endpoint, header e body já ficam definidos.',
      draw: () => {
        still(text(350, 36, 'Marcar dentista, sexta às 10h', 36) + requestCard(35));
        [
          ['met', 'POST'],
          ['end', '/eventos'],
          ['hea', HEADER],
          ['bod', BODY],
        ].forEach(([k, s], i) => appear(0.8 + i * 0.6, slot(k, s, 1, 35)));
        appear(0.4, labeled('developer', 110, 405, 'Programador', 1.4));
        appear(3.4, arrow(190, 405, 265, 405, ONE) + place(335, 405, badge('API'), 1.3));
        appear(4.1, arrow(405, 405, 480, 405, ONE) + labeled('calendar', 565, 405, 'Agenda', 1.4));
        appear(4.7, pill(335, 520, 210, '201 criado'));
      },
    },
    {
      id: 'complete-request',
      part: 'Exemplo prático: sua vez',
      question: 'O dentista mudou para as 11h. Complete o pedido.',
      height: 420,
      inline: true,
      draw: (ok) =>
        requestCard() +
        (ok ? slot('met', 'PATCH', 1) : box(36, 40, 166, 62, PAPER, 10) + text(119, 86, '?', 44)) +
        slot('end', '/eventos/7', 0) +
        slot('hea', HEADER, 0) +
        slot('bod', '{ "hora": "11h" }', 0) +
        eventCard(130, 350, 'sexta, 10h') +
        arrow(262, 365, 438, 365, ONE) +
        text(350, 340, 'evento 7', 32) +
        eventCard(570, 350, 'sexta, 11h'),
      options: [
        { label: '<code>GET</code>', why: 'GET só busca. O evento continuaria às 10h.', review: 'get-post' },
        {
          label: '<code>POST</code>',
          why: 'POST criaria um segundo dentista na agenda.',
          review: 'get-post',
        },
        { label: '<code>PATCH</code>', why: 'PATCH altera o evento 7, que já existe.', right: true },
      ],
    },
    {
      id: 'with-mcp',
      part: PART_3,
      title: 'Com MCP',
      text: 'Você pede em português, e a IA escolhe a tool. O server recebe e chama a mesma API.',
      draw: () => {
        const y = 100;
        still(
          box(16, 4, 668, 70, INK, 20) + text(350, 51, '“Marque o dentista na sexta, às 10h”', 35, PAPER),
        );
        appear(0.7, hostBox(y));
        appear(
          1.7,
          arrow(314, y + 130, 384, y + 130, TWO) +
            serverBox(
              y,
              place(539, y + 112, icon.bolt, 0.6) + code(539, y + 190, 'criar_evento', 33, INK, 'middle'),
            ),
        );
        appear(2.8, apiBelow(y));
        appear(
          3.6,
          arrow(470, y + 356, 425, y + 356, ONE) +
            place(355, y + 356, icon.calendar, 1.1) +
            box(24, y + 301, 240, 110, SOFT, 14) +
            text(144, y + 350, 'Dentista', 38) +
            text(144, y + 392, 'sexta às 10h', 31),
        );
      },
    },
    {
      id: 'not-a-replacement',
      part: PART_3,
      title: 'MCP não substitui a API',
      text: 'O programador vai direto à API. A IA chega à mesma API passando pelo MCP.',
      draw: () => {
        still(
          place(420, 270, badge('API'), 1.35) +
            arrow(492, 270, 540, 270, ONE) +
            labeled('calendar', 615, 270, 'Agenda', 1.3),
        );
        appear(0.6, labeled('developer', 112, 100, 'Programador', 1.25) + arrow(185, 125, 345, 225, ONE));
        appear(1.8, labeled('ai', 90, 420, 'IA', 1.25));
        appear(2.5, arrow(160, 420, 190, 420, TWO) + place(265, 420, badge('MCP', TWO, 108), 1.15));
        appear(3.2, arrow(332, 385, 372, 345, TWO));
      },
    },
    {
      id: 'side-by-side',
      part: PART_3,
      title: 'Lado a lado',
      text: 'Na API, o programador define o pedido no código. No MCP, a IA escolhe a tool na hora.',
      draw: () => {
        appear(
          0.4,
          box(16, 10, 326, 400, ONE, 24) +
            text(179, 78, 'API', 58, ON) +
            box(54, 100, 250, 180, PAPER, 20) +
            place(179, 190, icon.developer, 1.45) +
            text(179, 332, 'programador', 36, ON) +
            text(179, 378, 'escreve o pedido', 33, ON),
        );
        appear(
          1.6,
          box(358, 10, 326, 400, TWO, 24) +
            text(521, 78, 'MCP', 58, ON) +
            box(396, 100, 250, 180, PAPER, 20) +
            place(521, 194, icon.ai, 1.45) +
            text(521, 332, 'IA', 36, ON) +
            text(521, 378, 'escolhe a tool', 33, ON),
        );
        appear(
          2.8,
          box(16, 430, 668, 115, SOFT, 22) +
            place(110, 488, icon.calendar, 0.95) +
            text(400, 502, 'o mesmo evento', 46),
        );
      },
    },
    {
      id: 'final-1',
      final: true,
      question: 'Você pede isso a um app de IA com MCP. Quem escolhe a tool?',
      height: 150,
      draw: () =>
        place(70, 75, icon.person, 1.15) +
        box(150, 18, 400, 114, SOFT, 22) +
        text(350, 66, '“Onde está minha', 34) +
        text(350, 108, 'encomenda?”', 34) +
        place(635, 75, icon.package, 1),
      options: [
        {
          label: 'O programador',
          why: 'Ele define o pedido quando usa a API direto no código.',
          review: 'side-by-side',
        },
        {
          label: 'O server',
          why: 'O server mostra as tools, mas não decide qual usar.',
          review: 'tools-list',
        },
        { label: 'A IA', why: 'Ela lê a lista de tools e escolhe a certa.', right: true },
      ],
    },
    {
      id: 'final-2',
      final: true,
      question: 'Um site sem IA faz sempre este mesmo pedido. O que ele usa?',
      height: 190,
      draw: () =>
        labeled('browser', 75, 75, 'Site', 1.2) +
        arrow(155, 75, 200, 75) +
        box(214, 35, 290, 80, INK, 14) +
        code(359, 86, 'GET /previsao', 32, PAPER, 'middle') +
        arrow(518, 75, 563, 75) +
        place(
          625,
          75,
          '<circle cx="16" cy="-14" r="24" fill="var(--soft)"/><path d="M-32 30a20 20 0 0 1 2-40 26 26 0 0 1 48 6 17 17 0 0 1 2 34z" fill="var(--ink)"/>',
          1.1,
        ) +
        text(625, 159, 'Previsão', 30),
      options: [
        {
          label: 'Só o MCP',
          why: 'O MCP liga apps de IA a sistemas, e esse site não usa IA.',
          review: 'mcp',
        },
        { label: 'Só a API', why: 'O pedido é fixo no código, então a API basta.', right: true },
        {
          label: 'O MCP e a API',
          why: 'Não há IA para escolher nada: o pedido já está pronto.',
          review: 'only-api',
        },
      ],
    },
    {
      id: 'final-3',
      final: true,
      question: 'Qual é a relação entre MCP e API?',
      height: 150,
      draw: () =>
        place(180, 75, badge('MCP', TWO, 108), 1.25) +
        line(262, 75, 292, 75) +
        unknown(350, 75) +
        line(408, 75, 438, 75) +
        place(515, 75, badge('API'), 1.25),
      options: [
        {
          label: 'O MCP pode usar a API',
          why: 'O server do MCP costuma chamar a API do sistema.',
          right: true,
        },
        {
          label: 'O MCP substitui a API',
          why: 'A API continua lá, fazendo o trabalho por trás.',
          review: 'not-a-replacement',
        },
        {
          label: 'O MCP é igual à API',
          why: 'Uma é a porta de um sistema; o outro liga a IA a vários.',
          review: 'mcp',
        },
      ],
    },
  ],
});
