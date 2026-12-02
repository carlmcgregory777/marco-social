// C in versione cartone, disegnato in SVG (02/12/2026): costo zero, animabile.
// Caschetto viola a scodella, collo lungo, orecchie a sventola, baffoni neri, giacca nera, camicia viola, cravatta nera.
// Braccia a due segmenti con cinematica inversa: ogni posa dice solo dove stanno le mani.
import React from "react";

export const LINEA = "#241b2f";
const PELLE = "#f3c7a1";
const PELLE_OMBRA = "#e3a983";
const CAPELLI = "#8b6dff";
const CAPELLI_SCURO = "#5b3fd6";
const GIACCA = "#1d1a24";
const CAMICIA = "#6a4be0";
const SW = 6;

export type Posa =
  | "neutro" | "conserte" | "indica" | "indica_su" | "mani_testa" | "spallucce" | "pollice" | "fianchi"
  | "mento" | "tasche" | "soldi" | "telefono" | "saluto" | "legge" | "presenta" | "stop";
export type Espr = "normale" | "felice" | "shock" | "arrabbiato" | "dubbio" | "triste" | "furbo" | "sicuro";

type Mani = { l: [number, number]; r: [number, number]; spalle?: number; bl?: number; br?: number };
// coordinate nel riquadro 400×720 del personaggio (i piedi a y=715, centro x=200)
export const POSE: Record<Posa, Mani> = {
  neutro: { l: [104, 548], r: [296, 548] },
  conserte: { l: [262, 452], r: [138, 446], bl: -1, br: -1 },
  indica: { l: [104, 548], r: [500, 300] },
  indica_su: { l: [104, 548], r: [330, 95] },
  mani_testa: { l: [118, 150], r: [282, 150] },
  spallucce: { l: [30, 420], r: [370, 420], spalle: -16, bl: -1, br: -1 },
  pollice: { l: [104, 548], r: [345, 360], br: -1 },
  fianchi: { l: [146, 520], r: [254, 520] },
  mento: { l: [250, 470], r: [205, 262], bl: -1, br: -1 },
  tasche: { l: [128, 575], r: [272, 575] },
  soldi: { l: [80, 380], r: [320, 380], bl: -1, br: -1 },
  telefono: { l: [104, 548], r: [300, 250], br: -1 },
  saluto: { l: [104, 548], r: [355, 140] },
  legge: { l: [165, 410], r: [235, 410], bl: -1, br: -1 },
  presenta: { l: [104, 548], r: [440, 420], br: -1 },
  stop: { l: [104, 548], r: [360, 330], br: -1 },
};

const SPALLA_L: [number, number] = [120, 348];
const SPALLA_R: [number, number] = [280, 348];
const L1 = 122;
const L2 = 118;

// cinematica inversa a due ossa: dato spalla e mano, trova il gomito
function gomito(s: [number, number], m: [number, number], verso: number): [number, number] {
  const dx = m[0] - s[0], dy = m[1] - s[1];
  let d = Math.hypot(dx, dy);
  const max = L1 + L2 - 0.5;
  let t = m;
  if (d > max) { t = [s[0] + (dx / d) * max, s[1] + (dy / d) * max]; d = max; }
  const a = (L1 * L1 - L2 * L2 + d * d) / (2 * d);
  const h = Math.sqrt(Math.max(0, L1 * L1 - a * a));
  const px = s[0] + (a * (t[0] - s[0])) / d, py = s[1] + (a * (t[1] - s[1])) / d;
  return [px + (verso * h * (t[1] - s[1])) / d, py - (verso * h * (t[0] - s[0])) / d];
}

const mix = (a: number, b: number, k: number) => a + (b - a) * k;
export const mixPosa = (a: Mani, b: Mani, k: number): Mani => ({
  l: [mix(a.l[0], b.l[0], k), mix(a.l[1], b.l[1], k)],
  r: [mix(a.r[0], b.r[0], k), mix(a.r[1], b.r[1], k)],
  spalle: mix(a.spalle ?? 0, b.spalle ?? 0, k),
  bl: k < 0.5 ? a.bl : b.bl,
  br: k < 0.5 ? a.br : b.br,
});

const Braccio: React.FC<{ s: [number, number]; m: [number, number]; verso: number; mano: React.ReactNode | ((ang: number) => React.ReactNode); flipMano?: boolean }> = ({ s, m, verso, mano }) => {
  const g = gomito(s, m, verso);
  const dx = m[0] - g[0], dy = m[1] - g[1];
  const d = Math.hypot(dx, dy) || 1;
  const mm: [number, number] = d > L2 ? [g[0] + (dx / d) * L2, g[1] + (dy / d) * L2] : m;
  const ang = (Math.atan2(mm[1] - g[1], mm[0] - g[0]) * 180) / Math.PI;
  return (
    <g>
      <polyline points={`${s[0]},${s[1]} ${g[0]},${g[1]} ${mm[0]},${mm[1]}`} fill="none" stroke={LINEA} strokeWidth={46} strokeLinecap="round" strokeLinejoin="round" />
      <polyline points={`${s[0]},${s[1]} ${g[0]},${g[1]} ${mm[0]},${mm[1]}`} fill="none" stroke={GIACCA} strokeWidth={34} strokeLinecap="round" strokeLinejoin="round" />
      {/* polsino viola */}
      <circle cx={mm[0] - (dx / d) * 6} cy={mm[1] - (dy / d) * 6} r={15} fill={CAMICIA} stroke={LINEA} strokeWidth={4} />
      <g transform={`translate(${mm[0]},${mm[1]}) rotate(${ang})`}>{typeof mano === "function" ? mano(ang) : mano}</g>
    </g>
  );
};

// mani (disegnate con l'asse x lungo l'avambraccio)
const Pugno = () => <circle cx={10} cy={0} r={19} fill={PELLE} stroke={LINEA} strokeWidth={SW} />;
const Indice = () => (
  <g>
    <rect x={14} y={-8} width={42} height={16} rx={8} fill={PELLE} stroke={LINEA} strokeWidth={5} />
    <circle cx={10} cy={2} r={19} fill={PELLE} stroke={LINEA} strokeWidth={SW} />
  </g>
);
const Pollice: React.FC<{ ang: number }> = ({ ang }) => (
  <g>
    <g transform={`rotate(${-ang - 90} 10 0)`}><rect x={14} y={-8} width={34} height={16} rx={8} fill={PELLE} stroke={LINEA} strokeWidth={5} /></g>
    <circle cx={10} cy={0} r={20} fill={PELLE} stroke={LINEA} strokeWidth={SW} />
  </g>
);
const Palmo = () => (
  <g>
    <ellipse cx={16} cy={0} rx={24} ry={20} fill={PELLE} stroke={LINEA} strokeWidth={SW} />
    {[-12, -2, 8].map((y) => <rect key={y} x={30} y={y - 4} width={18} height={9} rx={4.5} fill={PELLE} stroke={LINEA} strokeWidth={3.5} />)}
  </g>
);

function Occhi({ e, guarda, chiusi }: { e: Espr; guarda: number; chiusi: number }) {
  const big = e === "shock" ? 1.3 : 1;
  const px = guarda * 6 + (e === "dubbio" ? 6 : 0);
  const occhio = (cx: number, lato: number) => {
    if (e === "felice") return <path key={cx} d={`M ${cx - 16} 176 Q ${cx} 156 ${cx + 16} 176`} fill="none" stroke={LINEA} strokeWidth={7} strokeLinecap="round" />;
    const ry = 19 * big * (1 - chiusi * 0.92) * (e === "furbo" ? 0.55 : 1);
    return (
      <g key={cx}>
        <ellipse cx={cx} cy={172} rx={16 * big} ry={Math.max(1.5, ry)} fill="#fff" stroke={LINEA} strokeWidth={5} />
        {chiusi < 0.6 && <circle cx={cx + px} cy={174 + (e === "furbo" ? 3 : 0)} r={e === "shock" ? 5 : 7.5} fill={LINEA} />}
        {chiusi < 0.6 && <circle cx={cx + px + 2.5} cy={170} r={2.2} fill="#fff" />}
      </g>
    );
  };
  return <g>{occhio(168, -1)}{occhio(232, 1)}</g>;
}

function Sopracciglia({ e }: { e: Espr }) {
  const s = { stroke: LINEA, strokeWidth: 8, strokeLinecap: "round" as const, fill: "none" };
  switch (e) {
    case "arrabbiato": return <g><path d="M 150 140 L 184 154" {...s} /><path d="M 250 140 L 216 154" {...s} /></g>;
    case "shock": return <g><path d="M 150 134 Q 168 124 186 134" {...s} /><path d="M 214 134 Q 232 124 250 134" {...s} /></g>;
    case "triste": return <g><path d="M 152 152 L 184 142" {...s} /><path d="M 248 152 L 216 142" {...s} /></g>;
    case "dubbio": return <g><path d="M 152 146 L 184 146" {...s} /><path d="M 214 138 Q 232 128 250 140" {...s} /></g>;
    case "furbo": return <g><path d="M 152 150 L 184 146" {...s} /><path d="M 214 140 Q 232 132 250 142" {...s} /></g>;
    default: return <g><path d="M 152 146 Q 168 140 184 146" {...s} /><path d="M 216 146 Q 232 140 248 146" {...s} /></g>;
  }
}

function Bocca({ e, apre }: { e: Espr; apre: number }) {
  if (apre > 0.05 || e === "shock") {
    const a = e === "shock" ? Math.max(0.8, apre) : apre;
    return <ellipse cx={200} cy={246} rx={14 + a * 6} ry={4 + a * 15} fill="#5a1f2a" stroke={LINEA} strokeWidth={5} />;
  }
  if (e === "felice" || e === "sicuro" || e === "furbo") return <path d={e === "furbo" ? "M 186 244 Q 206 256 222 238" : "M 180 240 Q 200 262 220 240"} fill={e === "felice" ? "#5a1f2a" : "none"} stroke={LINEA} strokeWidth={6} strokeLinecap="round" />;
  if (e === "triste" || e === "arrabbiato") return <path d="M 184 254 Q 200 240 216 254" fill="none" stroke={LINEA} strokeWidth={6} strokeLinecap="round" />;
  return <path d="M 188 246 L 212 246" stroke={LINEA} strokeWidth={6} strokeLinecap="round" />;
}

export const PersonaggioC: React.FC<{
  posa: Mani; posaNome: Posa; espr: Espr; apre?: number; chiusi?: number; guarda?: number; respiro?: number; saluto?: number;
}> = ({ posa, posaNome, espr, apre = 0, chiusi = 0, guarda = 0, respiro = 0, saluto = 0 }) => {
  const sp = posa.spalle ?? 0;
  const sL: [number, number] = [SPALLA_L[0], SPALLA_L[1] + sp];
  const sR: [number, number] = [SPALLA_R[0], SPALLA_R[1] + sp];
  const r: [number, number] = posaNome === "saluto" ? [posa.r[0] + Math.sin(saluto) * 22, posa.r[1]] : posa.r;
  const manoR = posaNome === "indica" || posaNome === "indica_su" ? <Indice /> : posaNome === "pollice" ? (a: number) => <Pollice ang={a} /> :
    posaNome === "spallucce" || posaNome === "presenta" || posaNome === "stop" || posaNome === "saluto" ? <Palmo /> : <Pugno />;
  const manoL = posaNome === "spallucce" ? <Palmo /> : <Pugno />;
  const davanti = posaNome === "conserte" || posaNome === "mento" || posaNome === "legge" || posaNome === "soldi" || posaNome === "telefono";
  const braccioL = <Braccio s={sL} m={posa.l} verso={posa.bl ?? 1} mano={manoL} />;
  const braccioR = <Braccio s={sR} m={r} verso={-(posa.br ?? 1)} mano={manoR} />;
  return (
    <svg viewBox="0 0 400 720" width="100%" height="100%" style={{ overflow: "visible" }}>
      {/* ombra a terra */}
      <ellipse cx={200} cy={712} rx={130} ry={16} fill="rgba(0,0,0,0.18)" />
      {/* gambe e scarpe */}
      <g>
        <rect x={146} y={520} width={50} height={176} rx={14} fill={GIACCA} stroke={LINEA} strokeWidth={SW} />
        <rect x={204} y={520} width={50} height={176} rx={14} fill={GIACCA} stroke={LINEA} strokeWidth={SW} />
        <path d="M 128 714 Q 128 684 160 684 L 198 684 L 198 714 Z" fill="#0d0b12" stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
        <path d="M 272 714 Q 272 684 240 684 L 202 684 L 202 714 Z" fill="#0d0b12" stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
      </g>
      {!davanti && braccioL}
      {!davanti && braccioR}
      <g transform={`translate(200 540) scale(${1 + respiro * 0.012} ${1 + respiro * 0.018}) translate(-200 -540)`}>
        {/* busto */}
        <path d={`M 112 ${360 + sp} Q 116 ${334 + sp} 150 ${328 + sp} L 250 ${328 + sp} Q 284 ${334 + sp} 288 ${360 + sp} L 276 548 Q 200 562 124 548 Z`} fill={GIACCA} stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
        {/* camicia e cravatta */}
        <path d={`M 166 ${328 + sp} L 200 452 L 234 ${328 + sp} Z`} fill={CAMICIA} stroke={LINEA} strokeWidth={5} strokeLinejoin="round" />
        <path d={`M 190 ${336 + sp} L 210 ${336 + sp} L 206 356 L 214 436 L 200 456 L 186 436 L 194 356 Z`} fill="#0b0a10" stroke={LINEA} strokeWidth={4} strokeLinejoin="round" />
        {/* risvolti */}
        <path d={`M 160 ${330 + sp} L 196 452 L 170 400 L 150 ${352 + sp}`} fill="#2a2633" stroke={LINEA} strokeWidth={4} strokeLinejoin="round" />
        <path d={`M 240 ${330 + sp} L 204 452 L 230 400 L 250 ${352 + sp}`} fill="#2a2633" stroke={LINEA} strokeWidth={4} strokeLinejoin="round" />
        <circle cx={200} cy={490} r={6} fill="#3a3544" stroke={LINEA} strokeWidth={3} />
        {posaNome === "tasche" && (
          <g>
            <path d="M 120 540 Q 110 590 140 600 Q 160 585 150 545 Z" fill="#fff" stroke={LINEA} strokeWidth={5} />
            <path d="M 280 540 Q 290 590 260 600 Q 240 585 250 545 Z" fill="#fff" stroke={LINEA} strokeWidth={5} />
          </g>
        )}
      </g>
      {/* collo lungo */}
      <rect x={178} y={236} width={44} height={110} rx={14} fill={PELLE} stroke={LINEA} strokeWidth={SW} />
      <rect x={181} y={300} width={38} height={14} fill={PELLE_OMBRA} opacity={0.6} />
      {/* testa */}
      <g transform={`translate(0 ${sp * 0.6})`}>
        {/* orecchie a sventola */}
        <ellipse cx={106} cy={190} rx={32} ry={44} transform="rotate(-14 106 190)" fill={PELLE} stroke={LINEA} strokeWidth={SW} />
        <ellipse cx={108} cy={192} rx={14} ry={24} transform="rotate(-14 108 192)" fill={PELLE_OMBRA} />
        <ellipse cx={294} cy={190} rx={32} ry={44} transform="rotate(14 294 190)" fill={PELLE} stroke={LINEA} strokeWidth={SW} />
        <ellipse cx={292} cy={192} rx={14} ry={24} transform="rotate(14 292 192)" fill={PELLE_OMBRA} />
        {/* viso */}
        <path d="M 116 160 Q 116 70 200 66 Q 284 70 284 160 L 282 206 Q 276 276 200 282 Q 124 276 118 206 Z" fill={PELLE} stroke={LINEA} strokeWidth={SW} />
        <ellipse cx={150} cy={214} rx={16} ry={9} fill="#f09a8a" opacity={0.45} />
        <ellipse cx={250} cy={214} rx={16} ry={9} fill="#f09a8a" opacity={0.45} />
        {/* caschetto a scodella */}
        <path d="M 104 178 Q 96 44 200 40 Q 304 44 296 178 L 282 178 Q 280 136 262 128 L 138 128 Q 120 136 118 178 Z" fill={CAPELLI} stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
        <path d="M 138 128 L 262 128" stroke={CAPELLI_SCURO} strokeWidth={5} />
        {[150, 175, 200, 225, 250].map((x) => <path key={x} d={`M ${x} 128 L ${x + 3} 106`} stroke={CAPELLI_SCURO} strokeWidth={3} opacity={0.7} />)}
        <path d="M 140 70 Q 180 52 226 58" fill="none" stroke="#c7b6ff" strokeWidth={9} strokeLinecap="round" opacity={0.8} />
        <Sopracciglia e={espr} />
        <Occhi e={espr} guarda={guarda} chiusi={chiusi} />
        {/* naso */}
        <path d="M 200 182 Q 188 212 196 218 Q 204 222 210 214" fill="none" stroke={LINEA} strokeWidth={5} strokeLinecap="round" />
        <Bocca e={espr} apre={apre} />
        {/* baffoni */}
        <g transform={`translate(0 ${-apre * 3})`}>
          <path d="M 200 226 Q 176 214 152 222 Q 128 230 120 220 Q 122 246 150 244 Q 180 242 200 234 Q 220 242 250 244 Q 278 246 280 220 Q 272 230 248 222 Q 224 214 200 226 Z" fill="#0b0a10" stroke={LINEA} strokeWidth={4} strokeLinejoin="round" />
        </g>
      </g>
      {davanti && braccioL}
      {davanti && braccioR}
      {/* oggetti in mano */}
      {posaNome === "telefono" && <g transform={`translate(${r[0] - 8},${r[1] - 70}) rotate(-8)`}><rect width={52} height={92} rx={9} fill="#111" stroke={LINEA} strokeWidth={4} /><rect x={5} y={8} width={42} height={72} rx={4} fill="#7fd0ff" /></g>}
      {posaNome === "legge" && <g transform="translate(150 330) rotate(-3)"><rect width={100} height={130} rx={4} fill="#fff" stroke={LINEA} strokeWidth={4} />{[20, 38, 56, 74, 92].map((y) => <rect key={y} x={14} y={y} width={y === 92 ? 40 : 72} height={7} rx={3} fill="#c9c3d6" />)}</g>}
      {posaNome === "soldi" && [posa.l, r].map((p, i) => (
        <g key={i} transform={`translate(${p[0]},${p[1] - 46})`}>
          {[-24, -8, 8, 24].map((a) => <rect key={a} x={-18} y={-40} width={36} height={60} rx={3} transform={`rotate(${a} 0 20)`} fill="#7fcf7a" stroke={LINEA} strokeWidth={3} />)}
        </g>
      ))}
    </svg>
  );
};
