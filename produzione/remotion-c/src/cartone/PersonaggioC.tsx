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
  mani_testa: { l: [130, 66], r: [270, 66] },
  spallucce: { l: [30, 420], r: [370, 420], spalle: -16, bl: -1, br: -1 },
  pollice: { l: [104, 548], r: [345, 360], br: -1 },
  fianchi: { l: [146, 520], r: [254, 520] },
  mento: { l: [250, 470], r: [204, 258], bl: -1, br: -1 },
  tasche: { l: [128, 575], r: [272, 575] },
  soldi: { l: [80, 380], r: [320, 380], bl: -1, br: -1 },
  telefono: { l: [104, 548], r: [282, 160], br: -1 },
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

// occhi: palpebra calata (sguardo impassibile di C), iride grigio-azzurra
const PALPEBRA: Record<Espr, number> = { normale: 0.42, sicuro: 0.5, furbo: 0.62, arrabbiato: 0.45, triste: 0.38, dubbio: 0.3, shock: 0, felice: 0 };
function Occhi({ e, guarda, chiusi }: { e: Espr; guarda: number; chiusi: number }) {
  const uid = React.useId().replace(/:/g, "");
  const big = e === "shock" ? 1.35 : 1;
  const px = guarda * 4 + (e === "dubbio" ? 4 : 0);
  const occhio = (cx: number, lato: number) => {
    if (e === "felice" && chiusi < 0.5) return <path key={cx} d={`M ${cx - 13} 180 Q ${cx} 166 ${cx + 13} 180`} fill="none" stroke={LINEA} strokeWidth={6} strokeLinecap="round" />;
    const rx = 14 * big, ry = 11 * big;
    let lid = Math.max(PALPEBRA[e], chiusi);
    if (e === "dubbio" && lato < 0) lid = 0.55;
    const top = 178 - ry, h = 2 * ry * lid;
    const inclina = e === "arrabbiato" ? -lato * 6 : e === "triste" ? lato * 5 : 0;
    return (
      <g key={cx}>
        <clipPath id={`o${uid}${lato}`}><ellipse cx={cx} cy={178} rx={rx} ry={ry} /></clipPath>
        <ellipse cx={cx} cy={178} rx={rx} ry={ry} fill="#fff" />
        <g clipPath={`url(#o${uid}${lato})`}>
          <circle cx={cx + px} cy={179} r={7.5 * (e === "shock" ? 0.8 : 1)} fill="#6f8296" />
          <circle cx={cx + px} cy={179} r={3.6} fill={LINEA} />
          <circle cx={cx + px + 2.5} cy={176} r={1.8} fill="#fff" />
          {lid > 0.01 && <path d={`M ${cx - rx - 2} ${top - 4} L ${cx + rx + 2} ${top - 4} L ${cx + rx + 2} ${top + h + inclina} L ${cx - rx - 2} ${top + h - inclina} Z`} fill={PELLE} />}
          {lid > 0.01 && <path d={`M ${cx - rx - 2} ${top + h - inclina} L ${cx + rx + 2} ${top + h + inclina}`} stroke={LINEA} strokeWidth={4} />}
        </g>
        <ellipse cx={cx} cy={178} rx={rx} ry={ry} fill="none" stroke={LINEA} strokeWidth={4} />
        {/* occhiaie leggere */}
        <path d={`M ${cx - 11} ${192 * 1 + (big - 1) * 10} Q ${cx} 197 ${cx + 11} ${192 + (big - 1) * 10}`} fill="none" stroke={PELLE_OMBRA} strokeWidth={3} strokeLinecap="round" />
      </g>
    );
  };
  return <g>{occhio(176, -1)}{occhio(224, 1)}</g>;
}

// sopracciglia folte e dritte
function Sopracciglia({ e }: { e: Espr }) {
  const s = { stroke: "#2a2230", strokeWidth: 10, strokeLinecap: "round" as const, fill: "none" };
  switch (e) {
    case "arrabbiato": return <g><path d="M 158 148 L 192 160" {...s} /><path d="M 242 148 L 208 160" {...s} /></g>;
    case "shock": return <g><path d="M 158 140 Q 175 130 192 140" {...s} /><path d="M 208 140 Q 225 130 242 140" {...s} /></g>;
    case "triste": return <g><path d="M 160 160 L 192 150" {...s} /><path d="M 240 160 L 208 150" {...s} /></g>;
    case "dubbio": return <g><path d="M 160 158 L 192 158" {...s} /><path d="M 208 146 Q 225 136 242 148" {...s} /></g>;
    case "furbo": return <g><path d="M 160 156 L 192 154" {...s} /><path d="M 208 148 Q 225 140 242 150" {...s} /></g>;
    default: return <g><path d="M 158 154 L 192 157" {...s} /><path d="M 208 157 L 242 154" {...s} /></g>;
  }
}

function Bocca({ e, apre }: { e: Espr; apre: number }) {
  if (apre > 0.05 || e === "shock") {
    const a = e === "shock" ? Math.max(0.8, apre) : apre;
    return <ellipse cx={200} cy={272 + a * 4} rx={11 + a * 5} ry={3 + a * 12} fill="#5a1f2a" stroke={LINEA} strokeWidth={4} />;
  }
  if (e === "felice") return <path d="M 184 268 Q 200 286 216 268 Z" fill="#5a1f2a" stroke={LINEA} strokeWidth={4} strokeLinejoin="round" />;
  if (e === "furbo" || e === "sicuro") return <path d={e === "furbo" ? "M 188 272 Q 204 278 216 266" : "M 186 270 Q 200 278 214 270"} fill="none" stroke={LINEA} strokeWidth={5} strokeLinecap="round" />;
  if (e === "triste" || e === "arrabbiato") return <path d="M 188 278 Q 200 268 212 278" fill="none" stroke={LINEA} strokeWidth={5} strokeLinecap="round" />;
  return <path d="M 190 273 L 210 273" stroke={LINEA} strokeWidth={5} strokeLinecap="round" />;
}

export const PersonaggioC: React.FC<{
  posa: Mani; posaNome: Posa; espr: Espr; apre?: number; chiusi?: number; guarda?: number; respiro?: number; saluto?: number; testa?: number;
}> = ({ posa, posaNome, espr, apre = 0, chiusi = 0, guarda = 0, respiro = 0, saluto = 0, testa = 0 }) => {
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
      {/* collo lunghissimo, con pomo d'Adamo */}
      <path d="M 184 236 L 182 346 L 218 346 L 216 236 Z" fill={PELLE} stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M 196 282 Q 203 290 198 300" fill="none" stroke={PELLE_OMBRA} strokeWidth={4} strokeLinecap="round" />
      <path d="M 185 250 Q 200 262 215 250" fill="none" stroke={PELLE_OMBRA} strokeWidth={5} opacity={0.7} />
      {/* testa (alzata: il collo resta lungo come nella foto di C) */}
      <g transform={`translate(0 ${-70 + sp * 0.6}) rotate(${testa} 200 310)`}>
        {/* orecchie enormi a sventola */}
        {[-1, 1].map((l) => (
          <g key={l} transform={`translate(${200 + l * 74} 188) rotate(${l * 24}) scale(${l} 1)`}>
            <path d="M 0 -30 Q 34 -66 58 -36 Q 74 -10 60 22 Q 46 52 10 40 Z" fill={PELLE} stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
            <path d="M 12 -18 Q 38 -46 50 -24 Q 58 -4 46 16 Q 36 30 16 26" fill="none" stroke={PELLE_OMBRA} strokeWidth={7} strokeLinecap="round" />
          </g>
        ))}
        {/* viso lungo e stretto */}
        <path d="M 140 118 Q 140 58 200 56 Q 260 58 260 118 L 262 206 Q 258 272 228 300 Q 200 318 172 300 Q 142 272 138 206 Z" fill={PELLE} stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
        {/* lati rasati */}
        <path d="M 142 150 Q 140 100 150 84 L 160 84 L 156 150 Z" fill="#8f7f86" opacity={0.35} />
        <path d="M 258 150 Q 260 100 250 84 L 240 84 L 244 150 Z" fill="#8f7f86" opacity={0.35} />
        {/* zigomi e mento */}
        <path d="M 150 222 Q 156 240 166 246" fill="none" stroke={PELLE_OMBRA} strokeWidth={4} strokeLinecap="round" />
        <path d="M 250 222 Q 244 240 234 246" fill="none" stroke={PELLE_OMBRA} strokeWidth={4} strokeLinecap="round" />
        {/* caschetto viola a scodella: piccolo, in cima, frangia tagliata dritta */}
        <path d="M 124 114 Q 118 48 200 42 Q 282 48 276 114 Z" fill={CAPELLI} stroke={LINEA} strokeWidth={SW} strokeLinejoin="round" />
        {[150, 176, 224, 250].map((x) => <path key={x} d={`M ${x} 112 L ${x + (x - 200) * 0.08} ${x < 160 || x > 240 ? 76 : 62}`} stroke={CAPELLI_SCURO} strokeWidth={2} opacity={0.3} />)}
        <path d="M 126 112 L 274 112" stroke={CAPELLI_SCURO} strokeWidth={5} />
        <path d="M 150 64 Q 190 50 240 56" fill="none" stroke="#c7b6ff" strokeWidth={8} strokeLinecap="round" opacity={0.8} />
        {/* neo sulla fronte */}
        <circle cx={212} cy={134} r={4.5} fill="#3b2a2a" />
        <Sopracciglia e={espr} />
        <Occhi e={espr} guarda={guarda} chiusi={chiusi} />
        {/* naso lungo */}
        <path d="M 198 170 L 192 226 Q 194 236 204 234 Q 212 232 210 226" fill="none" stroke={LINEA} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
        <Bocca e={espr} apre={apre} />
        {/* baffoni a manubrio */}
        <g transform={`translate(0 ${-apre * 3})`}>
          <path d="M 200 244 Q 186 232 166 236 Q 146 240 138 262 Q 136 272 128 274 Q 146 280 154 262 Q 164 254 182 258 Q 194 260 200 254 Q 206 260 218 258 Q 236 254 246 262 Q 254 280 272 274 Q 264 272 262 262 Q 254 240 234 236 Q 214 232 200 244 Z" fill="#141018" stroke={LINEA} strokeWidth={3.5} strokeLinejoin="round" />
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
