/* personajes.js - Golazo: motor de personajes pixel 32x32 (PF) + aspecto por nacionalidad (PFPais) */
/* === MOTOR: personajes pixel 32x32 (busto) ===
   Cara dibujada pixel a pixel a partir de la referencia del usuario (cabeza de 11 px de ancho, ojos en L,
   nariz de 2 puntos, boca de 3 px). Las coordenadas internas (c, r) son las de la referencia;
   se pintan en el lienzo de 32x32 con un desplazamiento fijo (OX, OY). */
const PF = (() => {
  const W = 32, H = 32, OX = 3, OY = 1;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const h2r = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
  const r2h = a => '#' + a.map(v => clamp(Math.round(v), 0, 255).toString(16).padStart(2, '0')).join('');
  const mul = (c, f) => r2h(h2r(c).map(v => v * f));
  const mix = (a, b, t) => { const A = h2r(a), B = h2r(b); return r2h(A.map((v, i) => v + (B[i] - v) * t)); };
  const lum = c => { const [r, g, b] = h2r(c); return 0.3 * r + 0.59 * g + 0.11 * b; };

  const KOL = '#141416';          /* contorno */
  const WHITE = '#e7e8ec';        /* blanco del ojo */

  /* La piel se oscurece suavemente hacia abajo (valores medidos en la referencia) */
  const rowF = r => r <= 9 ? 1.04 : r === 10 ? 1.01 : r === 11 ? 1.015 : r === 12 ? 1.0 : r === 13 ? 0.987 : r === 14 ? 0.978
    : r === 15 ? 0.96 : r === 16 ? 0.952 : r === 17 ? 0.94 : r === 18 ? 0.93 : r === 19 ? 0.92 : r === 20 ? 0.918 : 0.91;

  /* Cabeza: columnas [desde, hasta] de piel por fila (referencia) */
  const SKIN = {
    4: [10, 14], 5: [8, 16], 6: [7, 17], 7: [7, 17], 8: [7, 17], 9: [7, 17], 10: [7, 17], 11: [7, 17],
    12: [6, 18], 13: [6, 18], 14: [6, 18], 15: [7, 17], 16: [8, 16], 17: [8, 16], 18: [9, 15], 19: [9, 15], 20: [10, 14]
  };
  /* Camiseta / hombros: interior y contorno por fila */
  const SH = { 21: [[7, 9], [15, 17]], 22: [[5, 19]], 23: [[5, 19]], 24: [[3, 21]], 25: [[2, 22]] };
  for (let r = 26; r <= 30; r++) SH[r] = [[1, 23]];
  const OLN = { 20: [[7, 9], [15, 17]], 21: [[4, 6], [18, 20], [10, 14]], 22: [[3, 4], [20, 21]], 23: [[3, 4], [20, 21]], 24: [[2, 2], [22, 22]], 25: [[1, 1], [23, 23]] };
  for (let r = 26; r <= 30; r++) OLN[r] = [[0, 0], [24, 24]];

  /* Ánimo: cejas (fila de cada pixel: izq. exterior, medio, interior) y boca */
  const MOODS = {
    euforico: { brow: [10, 10, 10], mouth: 'euforico' },
    contento: { brow: [11, 11, 11], mouth: 'contento' },
    normal:   { brow: [11, 11, 11], mouth: 'normal' },
    serio:    { brow: [11, 11, 12], mouth: 'normal' },
    triste:   { brow: [11, 11, 10], mouth: 'triste' }
  };
  const MOOD_KEYS = ['euforico', 'contento', 'normal', 'serio', 'triste'];
  const moodFromMoral = m => m >= 85 ? 'euforico' : m >= 65 ? 'contento' : m >= 40 ? 'normal' : m >= 20 ? 'serio' : 'triste';

  const DEF = {
    piel: '#e8b29c', pelo: 'despeinado', peloColor: '#654531', mechaColor: null, cintaColor: '#9aa6bc',
    barba: 'ninguna', barbaColor: null,
    ojosColor: '#182c55', cejasColor: null,
    camiseta: '#c8312f', camiseta2: null
  };
  const HAIRS = ['calvo', 'despeinado', 'corto', 'caido', 'twists', 'rizado', 'largo', 'atras', 'volumen', 'lado', 'afro', 'arriba', 'modric', 'rabiot', 'pulisic', 'rizoscortos', 'cresta', 'cortotenido', 'cinta'];
  const BEARDS = ['ninguna', 'bigote', 'candado', 'barba', 'abierta', 'larga', 'perilla'];

  const toneHash = (c, r) => (((c * 7 + r * 13) % 5) === 0) ? 'L' : (((c * 5 + r * 11) % 7) === 0) ? 'D' : 'A';

  /* Peinados: cada uno dibuja celdas A (base), D (oscuro), L (claro) y K (contorno explícito) */
  const HAIR = {
    calvo() {},
    despeinado(seg) {            /* píxel a píxel de la referencia */
      seg(3, 10, 'KKKKK');
      seg(4, 8, 'KKAAAAAKK');
      seg(5, 7, 'KAAAADDAAAK');
      seg(6, 6, 'KDDAADDADADDK');
      seg(7, 6, 'KDDDALDADKKDK');
      seg(8, 6, 'KD..DDDKK..DK');
      seg(9, 6, 'KK.........KK');
    },
    corto(seg) {
      seg(4, 10, 'ALLLA'); seg(5, 8, 'ALLLLLLLA'); seg(6, 7, 'ALDAALLAADA'); seg(7, 7, 'AADAAADAAAA');
      seg(8, 7, 'DDADAAAADDD'); seg(9, 7, 'D'); seg(9, 17, 'D');
    },
    caido(seg) {
      seg(4, 10, 'ALLLA'); seg(5, 8, 'ALLLLLAAA'); seg(6, 7, 'ALDADLLAAAA'); seg(7, 7, 'AADADAADAAA'); seg(8, 7, 'AAADADAADAA');
      seg(9, 7, 'A'); seg(9, 12, 'DDAAAA'); seg(10, 7, 'A'); seg(10, 15, 'DAA');
    },
    twists(seg, span, s) {
      span(4, 9, 15); span(5, 8, 16); for (let r = 6; r <= 8; r++) span(r, 7, 17);
      s(7, 9, 'D'); s(17, 9, 'D');
      [[8, 2], [10, 3], [12, 4], [14, 3], [16, 2], [9, 1], [11, 2], [13, 2], [15, 1]].forEach(([c, h]) => {
        for (let r = 4 - h; r <= 3; r++) s(c, r, c % 2 === 0 ? 'A' : 'D');
      });
    },
    rizado(seg, span, s) {
      span(1, 9, 15); span(2, 7, 17); span(3, 6, 18);
      for (let r = 4; r <= 7; r++) span(r, 5, 19);
      span(8, 6, 18);
      [8, 9, 11, 12, 13, 15, 16].forEach(c => s(c, 9));
      [6, 7, 17, 18].forEach(c => s(c, 9));
    },
    atras(seg, span, s) {        /* tirado hacia atrás (Haaland) */
      span(3, 9, 15); span(4, 8, 16); span(5, 7, 17); span(6, 7, 17); span(7, 7, 17);
      [9, 11, 13, 15].forEach(c => { for (let r = 4; r <= 6; r++) s(c, r, 'L'); });
      [10, 12, 14].forEach(c => { for (let r = 5; r <= 7; r++) s(c, r, 'D'); });
      [7, 8, 16, 17].forEach(c => s(c, 8, 'D'));
    },
    volumen(seg, span, s) {      /* con volumen (Bruno Fernandes) - copiado de la referencia pixel a pixel */
      seg(2, 8, 'KKKKKKKKK');
      seg(3, 7, 'KADLADDDAAK');
      seg(4, 6, 'KAADLDAAADAAK');
      seg(5, 6, 'KALDAALLAADAK');
      seg(6, 5, 'KKLDALLLDALDLDK');
      seg(7, 5, 'KKLAADDDALLDADK');
      seg(8, 5, 'KAAAAKAALKDLADK');
      seg(9, 5, 'KADKKKDDD'); seg(9, 16, 'DDAK');
      seg(10, 5, 'KD'); seg(10, 11, 'AA'); seg(10, 18, 'DK');
      seg(11, 5, 'KD'); seg(11, 18, 'DK');
      s(5, 12, 'K'); s(19, 12, 'K'); s(5, 13, 'K'); s(19, 13, 'K'); s(5, 14, 'K'); s(19, 14, 'K');
    },
    lado(seg, span, s) {         /* de lado con raya (Dias) - copiado de la referencia pixel a pixel */
      seg(3, 10, 'AAAAA');
      seg(4, 8, 'AAADDDAD');
      seg(5, 7, 'AAAALLLDDLA');
      seg(6, 6, 'DAADLAAAADLAA');
      seg(7, 6, 'ADDLADDDDDLAA');
      seg(8, 6, 'DAAADDDDDDDAD');
      seg(9, 6, 'DDDA'); seg(9, 17, 'AD');
      s(6, 10, 'D'); s(18, 10, 'A'); s(6, 11, 'D'); s(18, 11, 'A');
    },
    afro(seg, span, s) {         /* afro corto hacia arriba (Isak) */
      span(2, 9, 15); span(3, 8, 16); span(4, 7, 17); for (let r = 5; r <= 7; r++) span(r, 7, 17);
      s(7, 8, 'D'); s(8, 8, 'D'); s(16, 8, 'D'); s(17, 8, 'D');
      for (let r = 2; r <= 7; r++) for (let c = 7; c <= 17; c++) { if (((c * 3 + r * 7) % 6) === 0) s(c, r, 'D'); }
    },
    arriba(seg, span, s) {       /* hacia arriba en punta (Courtois) - copiado de la referencia pixel a pixel */
      seg(2, 10, 'DADA');
      seg(3, 9, 'DAADAD');
      seg(4, 8, 'DDADADAD');
      seg(5, 8, 'ADADADAAD');
      seg(6, 7, 'DADADAAAADD');
      seg(7, 7, 'DDDDADADADD');
      seg(8, 7, 'AADDDDADDAA');
      seg(9, 9, 'DDDDDDD'); s(7, 9, 'D'); s(17, 9, 'D');
    },
    modric(seg, span, s) {       /* melena lisa (Modric) - copiada de la referencia pixel a pixel */
      seg(4, 9, 'ALDKAAA');
      seg(5, 7, 'AADDADADDLL');
      seg(6, 7, 'ADAADDDAADA');
      seg(7, 6, 'LDAAAADLAAADL');
      seg(8, 6, 'LDAAKKKKKAADL');
      seg(9, 5, 'ADKKK'); seg(9, 15, 'KKKAD');
      seg(10, 5, 'AA'); seg(10, 18, 'AA');
      seg(11, 5, 'AA'); seg(11, 18, 'AA');
      seg(12, 5, 'DD'); seg(12, 18, 'DD');
      s(5, 13, 'D'); seg(13, 19, 'D'); s(19, 14, 'D');
      s(6, 16, 'L'); s(6, 17, 'A'); s(18, 16, 'L'); s(18, 17, 'L');
      seg(18, 4, 'DLDA'); seg(18, 17, 'AD' + 'A');
      seg(19, 6, 'AA'); seg(19, 17, 'AA');
    },
    rabiot(seg, span, s) {       /* ondulado rizado (Rabiot) - copiado de la referencia pixel a pixel */
      seg(3, 9, 'AADKDAA');
      seg(4, 7, 'DADDADADDAD');
      seg(5, 6, 'AADADDDDDDAAAA');
      seg(6, 5, 'AADADDDDDAADDAD');
      seg(7, 5, 'DDADDADDDDADDDAD');
      seg(8, 4, 'DAD'); seg(8, 7, 'KKKKKKAKKKK'); seg(8, 18, 'DDA');
      seg(9, 3, 'DADL'); s(13, 9, 'K'); seg(9, 18, 'LDD');
      seg(10, 2, 'DADDL'); seg(10, 18, 'LDDD');
      seg(11, 2, 'DAAADA'); seg(11, 17, 'ADADAD');
      seg(12, 4, 'ADK'); seg(12, 18, 'DDAAD');
      seg(13, 3, 'ADD'); seg(13, 19, 'DD');
      seg(14, 4, 'DD'); seg(14, 19, 'DDA');
      seg(15, 4, 'DD'); seg(15, 18, 'DDAD');
      seg(16, 4, 'AAD'); seg(16, 18, 'DAD');
      seg(17, 5, 'DD'); seg(17, 18, 'DA');
      s(6, 18, 'A'); s(18, 18, 'A');
    },
    pulisic(seg, span, s) {      /* corto con entradas (Pulisic) - copiado de la referencia pixel a pixel */
      seg(4, 8, 'AAADDAAA');
      seg(5, 8, 'ADDAADAAA');
      seg(6, 7, 'AAAADALAADD');
      seg(7, 6, 'DDDAAADADADDA');
      seg(8, 6, 'ADKKKADAKKDAD');
      seg(9, 6, 'AK'); seg(9, 11, 'KKK'); seg(9, 16, 'LKA');
      s(6, 10, 'L'); s(18, 10, 'L'); s(18, 11, 'L');
    },
    rizoscortos(seg, span, s) {  /* corto con la parte de arriba teñida en puntas (Díaz, Bayern) - copiado de la referencia pixel a pixel */
      s(10, 2, 'a'); s(15, 2, 'a');
      seg(3, 5, 'KKKK'); seg(3, 9, 'aaadKdad'); seg(3, 17, 'KKK');
      seg(4, 5, 'aaaaaaaaaaaad'); seg(4, 18, 'K');
      seg(5, 5, 'KdaadaadaaaaaaK');
      seg(6, 5, 'DddDddddDdddDddD');
      seg(7, 4, 'KAADAAAAAADAAADAK');
      seg(8, 4, 'KADAAAKAAKDALDAAK');
      seg(9, 4, 'KADKKKKAK'); seg(9, 15, 'DKKAAK');
      seg(10, 4, 'KAA'); s(11, 10, 'K'); seg(10, 18, 'LAK');
      seg(11, 4, 'KDD'); seg(11, 18, 'LDK');
      seg(12, 4, 'KD'); seg(12, 19, 'AK');
      s(5, 13, 'K'); s(5, 14, 'K'); s(19, 13, 'K'); s(19, 14, 'K');
    },
    cresta(seg, span, s) {       /* cresta teñida con laterales rapados (Anton) */
      s(12, 0, 'l'); span(1, 11, 13, true); span(2, 10, 14, true); span(3, 10, 14, true); span(4, 10, 14, true); span(5, 10, 14, true);
      span(6, 11, 13, true);
      [[11, 1], [13, 2], [11, 3], [14, 3], [12, 4], [10, 5], [14, 5], [13, 6], [11, 4]].forEach(([c, r]) => s(c, r, 'd'));
      [[12, 1], [11, 2], [12, 3], [13, 4], [11, 5], [13, 5], [10, 3], [14, 2], [12, 6]].forEach(([c, r]) => s(c, r, 'l'));
      seg(5, 8, 'DD'); seg(5, 15, 'DD'); seg(6, 7, 'DDD'); seg(6, 15, 'DDD'); seg(7, 7, 'DD'); seg(7, 16, 'DD');
      s(7, 8, 'D'); s(17, 8, 'D'); s(7, 9, 'D'); s(17, 9, 'D');
    },
    cortotenido(seg, span, s) {  /* corto: mechas arriba y laterales en el color original */
      seg(2, 10, 'llllll');
      seg(3, 7, 'aalllddalaa');
      seg(4, 7, 'allladaaala');
      seg(5, 7, 'daladdaddad');
      seg(6, 7, 'DDAAdDAADDD');
      seg(7, 9, 'DDDDDDD');
      seg(4, 7, 'A'); seg(4, 17, 'A'); seg(5, 7, 'D'); seg(5, 17, 'D');
      seg(6, 7, 'DA'); seg(6, 16, 'AD'); seg(7, 7, 'AD'); seg(7, 16, 'DA'); seg(8, 7, 'DA'); seg(8, 16, 'AD'); s(7, 9, 'D'); s(17, 9, 'D');
    },
    cinta(seg, span, s) {        /* melena larga negra con cinta - copiada de la referencia pixel a pixel */
      seg(3, 9, 'KKKKKKK');
      seg(4, 7, 'KKAAADAAAKK');
      seg(5, 5, 'KKALDAAAAAALLK');
      seg(6, 5, 'KAAAAAAAAALAAK');
      seg(7, 5, 'KLAAAAAAALAAALK');
      seg(8, 5, 'KLLLLALAAALLALK');
      seg(9, 4, 'KAL'); seg(9, 7, 'ccccccccccc'); seg(9, 18, 'LAK');
      seg(10, 4, 'KAL'); seg(10, 7, 'xxxxxxxxxxx'); seg(10, 18, 'LAK');
      seg(11, 4, 'KAA'); seg(11, 18, 'AAK');
      seg(12, 4, 'KAA'); seg(12, 18, 'AAK');
      seg(13, 4, 'KA'); seg(13, 19, 'AK');
      seg(14, 5, 'K'); seg(14, 19, 'K');
      seg(15, 5, 'KAA'); seg(15, 17, 'LAK');
      seg(16, 5, 'KLD'); seg(16, 17, 'ALK');
      seg(17, 5, 'KAA'); seg(17, 17, 'DLK');
      seg(18, 4, 'KLAAA'); seg(18, 16, 'AAAAK');
      seg(19, 5, 'KAAD'); seg(19, 16, 'AAAK');
      seg(20, 6, 'KKKK'); seg(20, 15, 'KKKK');
      seg(21, 4, 'KKK'); seg(21, 18, 'KKK');
    },
    largo(seg, span, s) {
      span(4, 10, 14); span(5, 8, 16); span(6, 6, 18); span(7, 5, 19); span(8, 5, 19);
      span(9, 4, 9); span(9, 15, 20); span(10, 4, 8); span(10, 16, 20); span(11, 4, 7); span(11, 17, 20);
      [[9, 5], [12, 5], [15, 6], [8, 7], [11, 6], [16, 8]].forEach(([c, r]) => s(c, r, 'D'));
      [[10, 4], [13, 5], [9, 6], [14, 7]].forEach(([c, r]) => s(c, r, 'L'));
      for (let r = 12; r <= 25; r++) {
        const sh = (r >> 1) & 1;
        span(r, 4 - sh, 7); span(r, 17, 20 + sh);
      }
    }
  };

  function render(cfgIn, moodKey) {
    const cfg = Object.assign({}, DEF, cfgIn || {});
    const mood = MOODS[moodKey] || MOODS.normal;
    const buf = new Array(W * H).fill(null), tag = new Array(W * H).fill('');
    const P = (c, r, col, t) => {
      const x = c + OX, y = r + OY;
      if (x < 0 || x >= W || y < 0 || y >= H || !col) return;
      buf[y * W + x] = col; tag[y * W + x] = t || 'f';
    };
    const skin = r => mul(cfg.piel, rowF(r));

    /* ---- camiseta y hombros ---- */
    const sh1 = cfg.camiseta, sh2 = cfg.camiseta2 || null;
    const collar = lum(sh1) > 150 ? mul(sh1, 0.7) : mix(sh1, '#ffffff', 0.8);
    for (const r in SH) SH[r].forEach(([a, b]) => { for (let c = a; c <= b; c++) P(c, +r, (sh2 && ((c >> 1) & 1)) ? sh2 : sh1, 'sh'); });
    for (let c = 9; c <= 15; c++) P(c, 22, collar, 'sh');
    for (const r in OLN) OLN[r].forEach(([a, b]) => { for (let c = a; c <= b; c++) P(c, +r, KOL, 'ol'); });

    /* ---- cabeza ---- */
    for (const r in SKIN) { const [a, b] = SKIN[r]; for (let c = a; c <= b; c++) P(c, +r, skin(+r), 'f'); }
    for (let r = 12; r <= 14; r++) { P(6, r, mul(skin(r), 0.78), 'f'); P(18, r, mul(skin(r), 0.78), 'f'); }
    for (let r = 20; r <= 20; r++) for (let c = 7; c <= 9; c++) { P(c, r, KOL, 'ol'); P(24 - c, r, KOL, 'ol'); }
    /* nariz */
    P(11, 16, mul(skin(16), 0.79), 'f'); P(13, 16, mul(skin(16), 0.79), 'f');
    /* ojos (en L) */
    const iris = cfg.ojosColor;
    [[8, 13, WHITE], [9, 13, WHITE], [10, 13, iris], [9, 14, WHITE], [10, 14, iris]].forEach(([c, r, col]) => { P(c, r, col, 'f'); P(24 - c, r, col, 'f'); });
    /* cejas */
    const hairBase = cfg.peloColor, hairD = mul(hairBase, 0.69), hairL = mul(hairBase, 1.26);
    const browC = cfg.cejasColor || hairD;
    mood.brow.forEach((r, i) => { P(8 + i, r, browC, 'f'); P(16 - i, r, browC, 'f'); });

    /* ---- barba ---- */
    const beardC = cfg.barbaColor || hairBase, beardD = mul(beardC, 0.69);
    const B = (c, r, d) => P(c, r, d ? beardD : beardC, 'f');
    if (cfg.barba === 'bigote') {
      for (let c = 10; c <= 14; c++) B(c, 17);
    } else if (cfg.barba === 'candado') {
      for (let c = 10; c <= 14; c++) B(c, 17);
      B(10, 18); B(14, 18);
      for (let c = 10; c <= 14; c++) B(c, 19);
      for (let c = 11; c <= 13; c++) B(c, 20, true);
    } else if (cfg.barba === 'abierta') {
      /* barba con el bigote suelto (no se une a los laterales) - copiada de la referencia pixel a pixel */
      B(12, 16, true);
      for (let c = 10; c <= 14; c++) B(c, 17, true);
      B(8, 17); B(16, 17);
      B(8, 18, true); B(16, 18);
      B(9, 19); B(12, 19); B(15, 19);
      for (let c = 10; c <= 14; c++) B(c, 20);
    } else if (cfg.barba === 'larga') {
      /* barba larga - copiada de la referencia pixel a pixel */
      B(7, 16); B(17, 16);
      [[10, 0], [11, 1], [12, 0], [13, 1], [14, 0]].forEach(([c, d]) => B(c, 17, !!d));
      B(8, 18, true); B(9, 18); B(10, 18, true); B(14, 18, true); B(15, 18); B(16, 18, true);
      B(8, 19, true); B(9, 19, true); B(15, 19, true); B(16, 19, true);
      B(9, 20, true); B(11, 20); B(12, 20); B(13, 20); B(15, 20, true);
      B(10, 21); B(11, 21, true); B(12, 21, true); B(13, 21, true); B(14, 21);
      for (let c = 10; c <= 14; c++) P(c, 22, KOL, 'ol');
    } else if (cfg.barba === 'perilla') {
      /* perilla: solo la barbilla - copiada de la referencia pixel a pixel */
      B(12, 19); B(11, 20); B(12, 20, true); B(13, 20);
    } else if (cfg.barba === 'barba') {
      B(8, 16); B(16, 16);
      for (let c = 8; c <= 16; c++) B(c, 17);
      [9, 10, 14, 15].forEach(c => B(c, 18));
      for (let c = 9; c <= 15; c++) B(c, 19, true);
    }

    /* ---- boca ---- */
    const mc = mul(skin(18), 0.76), mdark = mul(skin(18), 0.55);
    switch (mood.mouth) {
      case 'euforico':
        P(10, 18, mdark, 'f'); P(14, 18, mdark, 'f');
        for (let c = 11; c <= 13; c++) { P(c, 18, '#f7f4ee', 'f'); P(c, 19, mul('#a03a3a', rowF(19)), 'f'); }
        break;
      case 'contento': P(11, 18, mc, 'f'); P(12, 19, mc, 'f'); P(13, 18, mc, 'f'); break;
      case 'triste': P(11, 19, mc, 'f'); P(12, 18, mc, 'f'); P(13, 19, mc, 'f'); break;
      default: for (let c = 11; c <= 13; c++) P(c, 18, mc, 'f');
    }

    /* ---- pelo ---- */
    const fn = HAIR[cfg.pelo] || HAIR.calvo;
    const mB = cfg.mechaColor || hairBase, mD = mul(mB, 0.69), mL = mul(mB, 1.26);
    const colOf = ch => ch === 'A' ? hairBase : ch === 'D' ? hairD : ch === 'L' ? hairL
      : ch === 'a' ? mB : ch === 'd' ? mD : ch === 'l' ? mL
      : ch === 'c' ? cfg.cintaColor : ch === 'x' ? mul(cfg.cintaColor, 0.35) : null;
    const seg = (r, c0, str) => { for (let i = 0; i < str.length; i++) { const ch = str[i]; if (ch === '.') continue; if (ch === 'K') P(c0 + i, r, KOL, 'ol'); else P(c0 + i, r, colOf(ch), 'h'); } };
    const s = (c, r, ch) => P(c, r, colOf(ch || toneHash(c, r)), 'h');
    const span = (r, c0, c1, m) => { for (let c = c0; c <= c1; c++) { const ch = toneHash(c, r); P(c, r, colOf(m ? ch.toLowerCase() : ch), 'h'); } };
    fn(seg, span, s);

    /* ---- contorno automático alrededor de lo que no es contorno explícito ---- */
    const out = buf.slice();
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      if (buf[y * W + x]) continue;
      for (const [dx, dy] of [[0, -1], [-1, 0], [1, 0], [0, 1]]) {
        const nx = x + dx, ny = y + dy;
        if (nx < 0 || nx >= W || ny < 0 || ny >= H) continue;
        if (buf[ny * W + nx] && tag[ny * W + nx] !== 'ol') { out[y * W + x] = KOL; break; }
      }
    }
    return out;
  }

  function draw(ctx, cfg, mood, x0, y0, scale) {
    const px = render(cfg, mood);
    for (let i = 0; i < px.length; i++) {
      if (!px[i]) continue;
      ctx.fillStyle = px[i];
      ctx.fillRect(x0 + (i % W) * scale, y0 + ((i / W) | 0) * scale, scale, scale);
    }
  }

  const SKINS = ['#f3c7b0', '#e8b29c', '#d49a72', '#b57a52', '#8d5a3a', '#5e3b26'];
  const HAIRC = ['#17120f', '#3b2a1f', '#654531', '#a9551e', '#d9b45a', '#FCF0E0', '#9a9a9a', '#FA75CA'];
  const EYEC = ['#182c55', '#4a7a4a', '#5a3b24', '#6a7a82', '#2b2b2b', '#7a5a2a'];
  const pick = a => a[(Math.random() * a.length) | 0];
  const random = () => ({
    piel: pick(SKINS), pelo: pick(HAIRS), peloColor: pick(HAIRC.slice(0, 7)), barba: pick(BEARDS), barbaColor: null,
    ojosColor: pick(EYEC), cejasColor: null, camiseta: DEF.camiseta, camiseta2: null
  });

  return { render, draw, random, moodFromMoral, MOODS, MOOD_KEYS, HAIRS, BEARDS, SKINS, HAIRC, EYEC, DEF, W, H };
})();
/* === FIN MOTOR === */

/* === PFPais: aspecto según nacionalidad (pesos por región + ajustes por país) ===
   PFPais.cfg(nac, rng, o)  -> cfg para PF.render   (o = {piel:0-5, edad, c1, c2})
   PFPais.svg(p, size, club, bgCol) -> SVG con caché (misma cara siempre para el mismo jugador) */
const PFPais = (() => {
  const HC = PF.HAIRC;                       /* 0 negro 1 cast.osc 2 castaño 3 pelirrojo 4 rubio 5 rubio pollo 6 canoso */
  const set = s => { const o = {}; s.split(' ').forEach(k => o[k] = 1); return o; };

  /* Región de cada país */
  const REG = {};
  const reg = (r, s) => s.split(' ').forEach(k => REG[k] = r);
  reg('norte', 'SE NO DK FI IS EE LV LT NL DE AT CH BE LU');
  reg('anglo', 'ENG SCO WAL NIR IE US CA AU NZ GB');
  reg('sur', 'ES PT IT GR MT CY AD SM FR AL XK ME MK BA');
  reg('este', 'PL CZ SK HU RO BG HR RS SI RU UA BY MD GE AM AZ KZ');
  reg('magreb', 'MA DZ TN LY EG MR TR IL SY LB JO IQ IR SA AE QA KW OM YE PS');
  reg('latam', 'AR UY CL CO PE EC VE PY BO MX CR PA GT SV HN NI');
  reg('caribe', 'BR DO CU PR HT JM TT');
  reg('africa', 'SN CI CM NG GH ML BF NE TD SD ET KE TZ AO MZ ZM ZW ZA GM GN GW SL LR TG BJ GA CG CD RW BI SO DJ ER CV UG MG NA BW');
  reg('asia', 'JP KR CN TW HK TH VN ID MY PH SG MN KP');
  reg('india', 'IN PK BD LK NP AF UZ TM');

  /* Pesos de peinado (índice de PF.HAIRS). Lo no listado vale 0. */
  const H = {
    base:   { despeinado:6, corto:8, caido:6, lado:6, atras:5, volumen:4, arriba:3, calvo:2, pulisic:4, modric:2, largo:1, rizado:2, rabiot:2, cinta:1, rizoscortos:1, cortotenido:1, cresta:.3 },
    norte:  { despeinado:5, corto:8, caido:7, lado:7, atras:9, volumen:3, arriba:2, calvo:3, pulisic:5, modric:3, largo:2, rizado:1, cinta:1, rizoscortos:1, cortotenido:1, cresta:.4 },
    anglo:  { despeinado:6, corto:9, caido:8, lado:7, atras:4, volumen:2, arriba:3, calvo:3, pulisic:6, modric:1, largo:1, rizado:2, rabiot:1, rizoscortos:2, cortotenido:2, cresta:.5 },
    sur:    { despeinado:6, corto:7, caido:5, lado:5, atras:7, volumen:7, arriba:4, calvo:3, pulisic:3, modric:3, largo:1, rizado:3, rabiot:3, cinta:2, rizoscortos:1, cortotenido:1, cresta:.3 },
    este:   { despeinado:6, corto:9, caido:6, lado:6, atras:5, volumen:3, arriba:3, calvo:5, pulisic:5, modric:3, largo:1, rizado:1, cinta:1, rizoscortos:1, cortotenido:1, cresta:.3 },
    magreb: { despeinado:5, corto:8, caido:4, lado:6, atras:7, volumen:6, arriba:4, calvo:2, pulisic:4, modric:2, largo:1, rizado:5, rabiot:3, cinta:1, rizoscortos:2, cortotenido:1, cresta:.4 },
    latam:  { despeinado:5, corto:7, caido:4, lado:5, atras:7, volumen:5, arriba:6, calvo:2, pulisic:3, modric:3, largo:3, rizado:4, rabiot:4, cinta:3, rizoscortos:1, cortotenido:2, cresta:.5 },
    caribe: { despeinado:4, corto:7, caido:3, lado:3, atras:4, volumen:3, arriba:5, calvo:2, pulisic:2, modric:2, largo:2, rizado:7, rabiot:5, cinta:3, afro:3, twists:3, rizoscortos:3, cortotenido:3, cresta:1 },
    africa: { despeinado:2, corto:8, caido:1, lado:1, atras:1, volumen:1, arriba:4, calvo:3, rizado:6, rabiot:3, afro:10, twists:6, rizoscortos:4, cortotenido:3, cresta:1.5, cinta:1 },
    asia:   { despeinado:6, corto:9, caido:9, lado:7, atras:3, volumen:2, arriba:5, calvo:1, pulisic:4, modric:2, largo:1, rizoscortos:3, cortotenido:3, cresta:.5 },
    india:  { despeinado:6, corto:8, caido:5, lado:6, atras:6, volumen:5, arriba:4, calvo:2, pulisic:3, modric:3, largo:2, rizado:3, rabiot:2, cinta:1, cresta:.2 }
  };
  /* Ajustes puntuales por país (se suman al perfil de su región) */
  const HP = {
    BR: { arriba:3, rizado:3, afro:2, twists:2, cortotenido:3, rizoscortos:2, cresta:1 },
    AR: { largo:3, atras:3, lado:2, rizado:2, cinta:2 },
    CO: { rizado:3, rabiot:3, largo:3 },
    NL: { atras:2, lado:2, rizoscortos:2 },
    HR: { modric:4, atras:2 },
    RS: { modric:2, volumen:2 },
    FR: { afro:2, twists:1, rizoscortos:2, cortotenido:2, rizado:2 },
    DE: { atras:2, lado:2 },
    IT: { atras:3, volumen:3 },
    PT: { atras:2, volumen:3, rabiot:2 },
    TR: { volumen:2, atras:2 },
    EG: { rizado:2, atras:2 },
    US: { pulisic:5, corto:2, rizoscortos:2, afro:1 },
    JP: { caido:3, rizoscortos:3 },
    KR: { caido:3, cortotenido:3 },
    NG: { twists:3, afro:2 }, GH: { twists:2 }, CM: { rizoscortos:2 }, SN: { twists:2, rizoscortos:2 },
    JM: { twists:4, afro:2 }, HT: { afro:2 }, ZA: { afro:-4, corto:3 }
  };
  /* Color de pelo [negro, cast.osc, castaño, pelirrojo, rubio, rubio pollo] */
  const C = {
    base: [30, 26, 24, 4, 12, 4], norte: [5, 18, 28, 7, 30, 12], anglo: [14, 24, 28, 12, 18, 4],
    sur: [38, 32, 22, 2, 5, 1], este: [18, 28, 28, 4, 18, 4], magreb: [66, 24, 8, 0, 2, 0],
    latam: [52, 28, 14, 1, 4, 1], caribe: [72, 20, 6, 0, 2, 0], africa: [92, 7, 1, 0, 0, 0],
    asia: [90, 8, 2, 0, 0, 0], india: [86, 11, 3, 0, 0, 0]
  };
  const CP = { IE: [10, 18, 24, 34, 12, 2], SCO: [10, 20, 24, 30, 14, 2], AR: [30, 34, 24, 2, 8, 2], UY: [30, 34, 24, 2, 8, 2], BR: [40, 28, 18, 2, 10, 2], IT: [34, 34, 24, 3, 5, 0] };
  /* Ojos [azul osc., verde, marrón, gris, negro, avellana] */
  const E = {
    base: [10, 8, 52, 6, 14, 10], norte: [40, 14, 18, 18, 2, 8], anglo: [32, 14, 28, 14, 4, 8], sur: [8, 10, 52, 4, 14, 12],
    este: [24, 12, 36, 14, 6, 8], magreb: [2, 6, 58, 1, 22, 11], latam: [3, 6, 56, 2, 21, 12], caribe: [1, 2, 58, 0, 34, 5],
    africa: [0, 0, 56, 0, 42, 2], asia: [0, 0, 36, 0, 64, 0], india: [0, 1, 54, 0, 42, 3]
  };
  /* Barba [ninguna, bigote, candado, barba, abierta, larga, perilla] */
  const B = {
    base: [54, 3, 4, 16, 6, 3, 6], norte: [52, 2, 3, 20, 5, 6, 4], anglo: [54, 2, 4, 18, 5, 5, 5], sur: [46, 4, 4, 20, 8, 4, 6],
    este: [48, 4, 4, 20, 8, 4, 6], magreb: [34, 4, 5, 28, 10, 8, 7], latam: [52, 4, 5, 18, 7, 3, 7], caribe: [52, 3, 5, 18, 8, 4, 8],
    africa: [58, 2, 4, 15, 6, 3, 8], asia: [82, 4, 3, 6, 2, 0, 3], india: [40, 8, 4, 26, 8, 6, 6]
  };
  const BP = { HR: [38, 3, 4, 28, 9, 7, 6], RS: [40, 4, 4, 26, 9, 7, 6], TR: [38, 6, 4, 26, 10, 7, 6], BR: [50, 3, 5, 18, 8, 4, 8] };

  const wpick = (w, rng) => { let t = 0; for (let i = 0; i < w.length; i++) t += w[i]; let x = rng() * t; for (let i = 0; i < w.length; i++) { x -= w[i]; if (x < 0) return i; } return 0; };
  const wkey = (obj, rng) => { const ks = Object.keys(obj); return ks[wpick(ks.map(k => Math.max(0, obj[k])), rng)]; };
  const regionOf = nac => REG[nac] || 'base';

  function cfg(nac, rng, o) {
    o = o || {};
    const rg = regionOf(nac), piel = o.piel == null ? 1 : o.piel, edad = o.edad || 25;
    const oscura = piel >= 4, media = piel >= 3;
    /* peinado */
    const hw = Object.assign({}, H[rg] || H.base);
    const hp = HP[nac]; if (hp) for (const k in hp) hw[k] = (hw[k] || 0) + hp[k];
    if (oscura) { hw.afro = (hw.afro || 0) + 7; hw.twists = (hw.twists || 0) + 4; hw.rizado = (hw.rizado || 0) + 3; hw.atras *= .3; hw.lado *= .3; hw.caido *= .3; }
    else if (media) { hw.rizado = (hw.rizado || 0) + 2; hw.afro = (hw.afro || 0) + 1.5; }
    else { hw.afro = Math.min(hw.afro || 0, .3); hw.twists = Math.min(hw.twists || 0, .3); }
    /* peinados "modernos" raros: solo jóvenes, minoría */
    if (edad > 27) { hw.cresta = 0; hw.cortotenido = 0; hw.rizoscortos = (hw.rizoscortos || 0) * .3; }
    if (edad <= 19) { hw.calvo = 0; hw.cinta = 0; }
    if (edad >= 34) hw.calvo = (hw.calvo || 0) + 14; else if (edad >= 30) hw.calvo = (hw.calvo || 0) + 5;
    if (edad >= 31) { hw.largo = 0; hw.cinta = (hw.cinta || 0) * .4; }
    const pelo = wkey(hw, rng);
    /* color de pelo */
    let cw = (CP[nac] || C[rg] || C.base).slice();
    if (oscura) cw = [93, 6, 1, 0, 0, 0]; else if (media) { cw[0] += 30; cw[4] = 0; cw[5] = 0; cw[3] = 0; } else if (piel === 2) { cw[4] *= .4; cw[5] = 0; cw[3] *= .5; }
    let ci = wpick(cw, rng);
    /* canas con la edad */
    const canas = edad >= 36 ? .8 : edad >= 33 ? .5 : edad >= 30 ? .22 : edad >= 28 ? .06 : 0;
    const peloColor = rng() < canas ? HC[6] : HC[ci];
    /* mechas teñidas (solo en peinados de puntas) */
    const teñido = pelo === 'rizoscortos' || pelo === 'cortotenido' || pelo === 'cresta';
    let mecha = null;
    if (teñido) {
      const op = oscura ? ['#d9b45a', '#FCF0E0', '#a9551e', '#FA75CA'] : ['#d9b45a', '#FCF0E0', '#FA75CA', '#a9551e', '#9a9a9a'];
      mecha = op[(rng() * op.length) | 0];
    }
    /* ojos */
    let ew = (E[rg] || E.base).slice();
    if (oscura) ew = [0, 0, 55, 0, 43, 2];
    const ojosColor = PF.EYEC[wpick(ew, rng)];
    /* barba */
    let bw = (BP[nac] || B[rg] || B.base).slice();
    if (edad <= 19) bw = [92, 4, 0, 3, 0, 0, 1]; else if (edad <= 21) bw = bw.map((v, i) => i ? v * .5 : v + 25);
    const barba = PF.BEARDS[wpick(bw, rng)];
    /* camiseta: colores del club o de la selección */
    return {
      piel: PF.SKINS[clampI(piel, 0, 5)], pelo, peloColor, mechaColor: mecha, cintaColor: ['#e7e8ec', '#9aa6bc', '#c8312f', '#2f5fc0', '#17120f', '#f2d21b', '#2e9c5a'][(rng() * 7) | 0],
      barba, barbaColor: null, ojosColor, cejasColor: null,
      camiseta: o.c1 || PF.DEF.camiseta, camiseta2: o.c2 && o.rayas ? o.c2 : null
    };
  }
  const clampI = (v, a, b) => Math.max(a, Math.min(b, v | 0));

  /* ---- render a SVG (rectángulos fusionados por fila) con caché ---- */
  const cache = new Map();
  function pixelsToSvg(px, size, bg) {
    let s = '<svg class="pv" width="' + size + '" height="' + size + '" viewBox="0 0 32 32" shape-rendering="crispEdges" aria-hidden="true">';
    if (bg) s += '<rect width="32" height="32" rx="6" fill="' + bg + '"/>';
    for (let y = 0; y < 32; y++) {
      let x = 0;
      while (x < 32) {
        const c = px[y * 32 + x];
        if (!c) { x++; continue; }
        let x2 = x + 1;
        while (x2 < 32 && px[y * 32 + x2] === c) x2++;
        s += '<rect x="' + x + '" y="' + y + '" width="' + (x2 - x) + '" height="1" fill="' + c + '"/>';
        x = x2;
      }
    }
    return s + '</svg>';
  }
  function moodOf(p) {
    const m = p.moral != null ? p.moral : p.mor != null ? p.mor : null;
    return m == null ? 'normal' : PF.moodFromMoral(m);
  }
  /* p: {nom,n,nac,edad,moral?}; o: {rng, piel, c1, c2, bg, key} */
  function svg(p, size, o) {
    const mood = moodOf(p);
    const key = [o.key, size, mood, p.edad, o.piel, o.c1, o.c2, o.bg].join('|');
    let s = cache.get(key);
    if (!s) {
      const c = cfg(p.nac || 'ES', o.rng, { piel: o.piel, edad: p.edad, c1: o.c1, c2: o.c2, rayas: o.rayas });
      s = pixelsToSvg(PF.render(c, mood), size, o.bg);
      if (cache.size > 4000) cache.clear();
      cache.set(key, s);
    }
    return s;
  }
  return { cfg, svg, regionOf, cache };
})();
