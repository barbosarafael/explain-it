// ONE is the server (the original). TWO is the cache (the copy).
const PART_1 = 'Parte técnica';
const PART_2 = 'Exemplo prático';
const photo = (color = SOFT, face = INK) =>
  `<rect x="-46" y="-46" width="92" height="92" rx="12" fill="${color}" stroke="${INK}" stroke-width="6"/><circle cy="-10" r="15" fill="${face}"/><path d="M-28 34c0-24 12-30 28-30s28 6 28 30z" fill="${face}"/>`;
const server = (x, y) => place(x, y, icon.server.replaceAll('--two', '--one'), 1.4) + text(x, y + 104, 'servidor', 30);
const phone = (x, y, inside = '') =>
  box(x - 95, y - 170, 190, 340, INK, 26) + box(x - 80, y - 150, 160, 300, PAPER, 14) + inside;
const cacheSlot = (x, y, filled) =>
  box(x - 66, y - 60, 132, 176, TWO, 14) +
  text(x, y + 100, 'cache', 32, ON) +
  (filled ? place(x, y, photo(PAPER), 0.9) : place(x, y, box(-44, -44, 88, 88, PAPER, 10)));

lesson({
  size: 'medium',
  title: 'O que é cache?',
  done: 'Você pegou a ideia do cache.',
  screens: [
    {
      id: 'cache',
      part: PART_1,
      title: 'Cache: uma cópia por perto',
      text: 'Cache é uma cópia guardada por perto. Ela evita buscar a mesma coisa de novo.',
      draw: () => {
        still(server(590, 230));
        appear(0.4, phone(120, 260) + text(120, 480, 'seu celular', 30));
        travel(1, [590, 210], [120, 210], place(0, 0, photo(), 0.9));
        appear(2.2, cacheSlot(120, 230, true));
        appear(2.8, arrow(500, 230, 235, 230, ONE) + text(368, 205, 'foto', 32));
      },
    },
    {
      id: 'no-cache',
      part: PART_1,
      title: 'Sem cache: buscar toda vez',
      text: 'Sem cache, o app busca a foto no servidor toda vez. Isso gasta tempo e internet.',
      draw: () => {
        still(phone(110, 270, place(110, 270, photo(), 1.1)) + server(600, 250));
        [130, 270, 410].forEach((y, i) =>
          appear(0.5 + i * 0.9, arrow(490, y, 225, y, ONE) + text(358, y - 22, `${i + 1}ª vez`, 34)),
        );
      },
    },
    {
      id: 'hit',
      part: PART_1,
      title: 'Hit: estava no cache',
      text: 'Se a cópia já está no cache, é um hit. A foto aparece quase na hora.',
      draw: () => {
        still(phone(130, 270) + cacheSlot(360, 240, true) + server(600, 230));
        appear(0.8, arrow(285, 240, 235, 240, TWO));
        appear(1.3, place(130, 250, photo(), 1.2));
        appear(1.9, pill(245, 505, 190, 'hit', TWO, ON) + place(115, 505, icon.check, 0.55));
        appear(2.6, text(560, 505, 'nem foi usado', 30));
      },
    },
    {
      id: 'miss',
      part: PART_1,
      title: 'Miss: não estava no cache',
      text: 'Se a cópia não está lá, é um miss. O app busca no servidor e guarda uma cópia.',
      draw: () => {
        still(phone(130, 270) + cacheSlot(360, 240, false) + server(600, 230));
        appear(0.6, pill(245, 505, 190, 'miss', ONE, ON) + place(115, 505, icon.cross, 0.55));
        travel(1.2, [600, 230], [360, 240], place(0, 0, photo(), 0.8));
        appear(2.4, arrow(515, 240, 440, 240, ONE) + cacheSlot(360, 240, true));
        appear(3, arrow(285, 240, 235, 240, TWO) + place(130, 250, photo(), 1.2));
      },
    },
    {
      id: 'check-hit',
      part: 'Pausa: sua vez',
      question: 'A cópia da foto já está no cache. O que acontece?',
      height: 260,
      draw: () => place(120, 120, icon.phone, 1.9) + unknown(300, 120) + cacheSlot(500, 95, true),
      options: [
        { label: 'Miss: busca no servidor', why: 'Miss é quando a cópia não está no cache.', review: 'miss' },
        { label: 'O app baixa outra cópia', why: 'Baixar de novo é o que acontece sem cache.', review: 'no-cache' },
        { label: 'Hit: a foto abre dali', why: 'A cópia está por perto, então o servidor nem é usado.', right: true },
      ],
    },
    {
      id: 'ttl',
      part: PART_1,
      title: 'TTL: o prazo de validade',
      text: 'O TTL diz por quanto tempo a cópia vale. Depois do prazo, o app busca de novo.',
      draw: () => {
        still(cacheSlot(130, 170, true));
        appear(0.5, place(350, 170, icon.clock, 1.7) + text(350, 300, 'TTL: 1 dia', 36));
        appear(1.4, box(30, 370, 420, 70, TWO, 14) + text(240, 417, 'cópia vale', 34, ON));
        appear(2.4, box(460, 370, 210, 70, ONE, 14) + text(565, 417, 'venceu', 34, ON));
        appear(3, server(590, 160) + text(565, 490, 'busca de novo', 30));
      },
    },
    {
      id: 'invalidate',
      part: PART_1,
      title: 'Invalidar: descartar a cópia',
      text: 'Quando o original muda, a cópia fica velha. Invalidar é jogar essa cópia fora.',
      draw: () => {
        still(server(590, 170) + cacheSlot(130, 170, true));
        appear(0.6, place(430, 170, photo(ONE, ON), 1.1) + text(430, 275, 'foto nova', 30));
        appear(1.5, pill(130, 340, 210, 'cópia velha', INK, PAPER, 30));
        appear(2.2, arrow(130, 380, 130, 425, INK) + place(130, 485, icon.trash, 1.1));
        appear(2.8, text(400, 498, 'invalidar', 44, TWO));
      },
    },
    {
      id: 'in-practice',
      part: PART_2,
      title: 'Ana trocou a foto',
      text: 'Ana trocou a foto, mas você ainda vê a antiga. O app mostrou a cópia do cache.',
      draw: () => {
        still(place(90, 110, icon.person, 1.3) + text(90, 215, 'Ana', 32));
        appear(0.5, arrow(170, 110, 235, 110, ONE) + place(310, 110, photo(ONE, ON), 1.2) + text(310, 215, 'foto nova', 30));
        appear(1.2, arrow(385, 110, 460, 110, ONE) + server(570, 100));
        appear(2, cacheSlot(310, 350, true) + text(310, 520, 'foto antiga', 30));
        appear(2.8, arrow(230, 370, 170, 370, TWO) + place(90, 360, icon.phone, 1.5) + text(90, 475, 'você', 32));
      },
    },
    {
      id: 'complete-update',
      part: 'Exemplo prático: sua vez',
      question: 'O que o app faz para mostrar a foto nova da Ana?',
      height: 330,
      draw: (done) =>
        [
          ['1', done ? 'invalida a cópia' : '?', done ? TWO : SOFT, done ? ON : INK],
          ['2', 'busca a foto nova', INK, PAPER],
          ['3', 'guarda no cache', INK, PAPER],
        ]
          .map(
            ([n, words, color, ink], i) =>
              place(60, 60 + i * 105, `<circle r="32" fill="${ONE}"/>`) +
              text(60, 72 + i * 105, n, 34, ON) +
              box(115, 20 + i * 105, 565, 80, color, 14) +
              text(397, 73 + i * 105, words, 38, ink),
          )
          .join(''),
      options: [
        { label: 'Invalida a cópia', why: 'Sem a cópia velha, o app busca a foto nova.', right: true },
        { label: 'Lê o cache de novo', why: 'O cache ainda guarda a foto antiga.', review: 'in-practice' },
        { label: 'Aumenta o TTL', why: 'Um prazo maior faria a cópia velha durar mais.', review: 'ttl' },
      ],
    },
    {
      id: 'side-by-side',
      part: PART_2,
      title: 'Lado a lado',
      text: 'Sem cache, tudo vem do servidor. Com cache, a cópia resolve até ficar velha.',
      draw: () => {
        const card = (x, color, title, art, a, b) =>
          box(x, 14, 326, 520, color, 24) +
          text(x + 163, 80, title, 44, ON) +
          box(x + 30, 110, 266, 230, PAPER, 20) +
          art +
          text(x + 163, 410, a, 34, ON) +
          text(x + 163, 470, b, 34, ON);
        appear(0.4, card(16, ONE, 'Sem cache', place(179, 225, icon.server.replaceAll('--two', '--one'), 1.8), 'mais lento', 'sempre atual'));
        appear(1.6, card(358, TWO, 'Com cache', place(521, 225, photo(), 1.6), 'mais rápido', 'pode ficar velho'));
      },
    },
    {
      id: 'final-1',
      final: true,
      question: 'Uma loja mudou o preço, mas o site mostra o antigo. Qual a causa provável?',
      height: 200,
      draw: () =>
        place(110, 100, icon.cart, 1.6) +
        box(220, 40, 200, 120, SOFT, 18) +
        text(320, 115, 'R$ 50', 44) +
        unknown(490, 100) +
        place(620, 100, icon.browser, 1.2),
      options: [
        { label: 'O cache deu miss', why: 'Com um miss, o site buscaria o preço novo.', review: 'miss' },
        { label: 'O site usou uma cópia velha', why: 'A cópia no cache ainda não foi invalidada.', right: true },
        { label: 'O TTL já venceu', why: 'Depois do prazo, o site buscaria o preço de novo.', review: 'ttl' },
      ],
    },
  ],
});
