// Scene di sfondo in stile cartone (SVG 1080×1920), disegnate nel codice: costo zero.
// Il pavimento sta sotto y≈1560, dove poggia C.
import React from "react";
import { LINEA } from "./PersonaggioC";

const L = { stroke: LINEA, strokeWidth: 7, strokeLinejoin: "round" as const };
const l4 = { stroke: LINEA, strokeWidth: 4, strokeLinejoin: "round" as const };

const Vignetta = () => (
  <>
    <defs>
      <radialGradient id="vig" cx="50%" cy="45%" r="75%">
        <stop offset="60%" stopColor="rgba(0,0,0,0)" />
        <stop offset="100%" stopColor="rgba(40,20,10,0.35)" />
      </radialGradient>
    </defs>
    <rect width={1080} height={1920} fill="url(#vig)" />
  </>
);

const Pavimento: React.FC<{ c1: string; c2: string; y?: number; piastrelle?: boolean }> = ({ c1, c2, y = 1480, piastrelle }) => (
  <g>
    <rect x={0} y={y} width={1080} height={1920 - y} fill={c1} />
    {piastrelle
      ? Array.from({ length: 12 }).map((_, i) => <path key={i} d={`M ${540 + (i - 6) * 40} ${y} L ${540 + (i - 6) * 220} 1920`} stroke={c2} strokeWidth={4} />)
      : Array.from({ length: 8 }).map((_, i) => <rect key={i} x={0} y={y + 40 + i * 70} width={1080} height={5} fill={c2} />)}
    <rect x={0} y={y - 6} width={1080} height={14} fill={c2} {...l4} />
  </g>
);

const Finestra: React.FC<{ x: number; y: number; w: number; h: number; cielo: string; notte?: boolean }> = ({ x, y, w, h, cielo, notte }) => (
  <g>
    <rect x={x - 14} y={y - 14} width={w + 28} height={h + 28} rx={8} fill="#e9d7bd" {...L} />
    <rect x={x} y={y} width={w} height={h} fill={cielo} {...l4} />
    {notte ? <g><circle cx={x + w * 0.72} cy={y + h * 0.3} r={34} fill="#fff4c2" /><circle cx={x + w * 0.72 + 14} cy={y + h * 0.3 - 8} r={30} fill={cielo} /></g>
      : <g><ellipse cx={x + w * 0.3} cy={y + h * 0.3} rx={70} ry={26} fill="#fff" opacity={0.9} /><ellipse cx={x + w * 0.65} cy={y + h * 0.55} rx={90} ry={30} fill="#fff" opacity={0.8} /></g>}
    <rect x={x + w / 2 - 5} y={y} width={10} height={h} fill="#e9d7bd" {...l4} />
    <rect x={x} y={y + h / 2 - 5} width={w} height={10} fill="#e9d7bd" {...l4} />
  </g>
);

const Pianta: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {[-50, -20, 10, 40].map((a, i) => <ellipse key={i} cx={Math.sin((a * Math.PI) / 180) * 60} cy={-90 - Math.cos((a * Math.PI) / 180) * 50} rx={26} ry={60} transform={`rotate(${a} ${Math.sin((a * Math.PI) / 180) * 60} ${-90 - Math.cos((a * Math.PI) / 180) * 50})`} fill={i % 2 ? "#4f9a52" : "#62b065"} {...l4} />)}
    <path d="M -50 -40 L 50 -40 L 38 40 L -38 40 Z" fill="#c8693d" {...L} />
  </g>
);

const Lampada: React.FC<{ x: number; luce?: boolean }> = ({ x, luce = true }) => (
  <g>
    <rect x={x - 3} y={0} width={6} height={260} fill={LINEA} />
    {luce && <path d={`M ${x - 110} 330 L ${x + 110} 330 L ${x + 420} 1500 L ${x - 420} 1500 Z`} fill="#fff3b0" opacity={0.12} />}
    <path d={`M ${x - 110} 330 Q ${x} 210 ${x + 110} 330 Z`} fill="#e8b84a" {...L} />
    <ellipse cx={x} cy={334} rx={30} ry={12} fill="#fff7cf" />
  </g>
);

function Carta() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#f4ecdf" />
      {Array.from({ length: 24 }).map((_, i) => Array.from({ length: 13 }).map((__, j) => <circle key={`${i}-${j}`} cx={j * 90 + 30} cy={i * 90 + 30} r={3} fill="#e6dccb" />))}
      <Vignetta />
    </g>
  );
}

function Aeroporto() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#dfe9f2" />
      <rect x={0} y={260} width={1080} height={760} fill="#9fd3f5" {...L} />
      <ellipse cx={260} cy={420} rx={110} ry={34} fill="#fff" opacity={0.9} />
      <ellipse cx={780} cy={520} rx={140} ry={40} fill="#fff" opacity={0.85} />
      {/* aereo */}
      <g transform="translate(560 700) rotate(-8)">
        <path d="M -330 0 Q -330 -46 -270 -50 L 260 -50 Q 330 -40 360 0 Q 330 40 260 46 L -270 46 Q -330 42 -330 0 Z" fill="#fff" {...L} />
        <path d="M -40 10 L 120 10 L 20 170 L -60 170 Z" fill="#cfd8e3" {...L} />
        <path d="M -300 -40 L -250 -150 L -200 -150 L -210 -46 Z" fill="#6a4be0" {...L} />
        {Array.from({ length: 10 }).map((_, i) => <circle key={i} cx={-200 + i * 44} cy={-14} r={11} fill="#7fb6e6" {...l4} />)}
        <path d="M 300 -24 Q 336 -16 344 0 L 300 0 Z" fill="#2b2140" />
      </g>
      {[0, 270, 540, 810, 1080].map((x) => <rect key={x} x={x - 12} y={250} width={24} height={780} fill="#5d6b7a" {...l4} />)}
      {/* tabellone */}
      <g transform="translate(90 1080)">
        <rect width={420} height={230} rx={12} fill="#1b1f2a" {...L} />
        <text x={24} y={50} fill="#ffd84d" fontFamily="JetBrains Mono, monospace" fontSize={30} fontWeight={700}>PARTENZE</text>
        {["FCO 10:40  RITARDO", "BCN 11:05  RITARDO", "LIS 11:30  CANCELL."].map((t, i) => <text key={i} x={24} y={104 + i * 44} fill={i === 2 ? "#ff6b6b" : "#ffb347"} fontFamily="JetBrains Mono, monospace" fontSize={26}>{t}</text>)}
      </g>
      {/* sedie */}
      {[620, 740, 860].map((x) => <g key={x}><rect x={x} y={1290} width={100} height={110} rx={14} fill="#4b5b9c" {...L} /><rect x={x + 10} y={1400} width={10} height={80} fill={LINEA} /><rect x={x + 80} y={1400} width={10} height={80} fill={LINEA} /></g>)}
      <Pavimento c1="#c9ced6" c2="#b3b9c3" piastrelle />
      <Vignetta />
    </g>
  );
}

function Cucina() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#e9c995" />
      <rect x={0} y={1060} width={1080} height={420} fill="#d9b47a" />
      {Array.from({ length: 6 }).map((_, i) => <rect key={i} x={0} y={1080 + i * 66} width={1080} height={3} fill="#c99f63" />)}
      <Finestra x={120} y={380} w={300} h={380} cielo="#273a6b" notte />
      {/* frigo */}
      <rect x={800} y={640} width={220} height={840} rx={20} fill="#f2ede4" {...L} />
      <rect x={800} y={900} width={220} height={8} fill={LINEA} />
      <rect x={830} y={720} width={10} height={120} rx={5} fill="#9aa" />
      <rect x={830} y={960} width={10} height={160} rx={5} fill="#9aa" />
      {/* mensola */}
      <rect x={480} y={560} width={260} height={18} fill="#9c6b3e" {...l4} />
      <Pianta x={540} y={520} s={0.6} />
      <rect x={640} y={470} width={50} height={90} rx={8} fill="#d9534f" {...l4} />
      <Lampada x={540} />
      {/* tavolo */}
      <rect x={140} y={1300} width={800} height={36} rx={10} fill="#a4693a" {...L} />
      <rect x={180} y={1336} width={30} height={170} fill="#8a5730" {...l4} />
      <rect x={870} y={1336} width={30} height={170} fill="#8a5730" {...l4} />
      <g transform="translate(760 1250)"><path d="M -40 0 L 40 0 L 32 50 L -32 50 Z" fill="#fff" {...l4} /><path d="M 40 12 Q 66 18 40 38" fill="none" {...l4} /></g>
      <Pavimento c1="#b9764a" c2="#a3653c" />
      <Vignetta />
    </g>
  );
}

function Negozio() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#e8eef5" />
      <rect x={0} y={250} width={1080} height={110} fill="#6a4be0" {...L} />
      <text x={540} y={330} textAnchor="middle" fill="#fff" fontFamily="Anton, Impact, sans-serif" fontSize={74} letterSpacing={4}>ELETTRONICA</text>
      {[460, 760, 1060].map((y, r) => (
        <g key={y}>
          <rect x={40} y={y + 170} width={1000} height={22} fill="#b9c3cf" {...l4} />
          {[70, 330, 590, 850].map((x, i) => (
            <g key={x}>
              <rect x={x} y={y} width={190} height={160} rx={10} fill={(i + r) % 3 === 0 ? "#2b2f3a" : "#3a3f4d"} {...l4} />
              <rect x={x + 12} y={y + 12} width={166} height={110} rx={4} fill={["#7fd0ff", "#ffb3c7", "#b5f0a0", "#ffe08a"][(i + r) % 4]} />
              <rect x={x + 60} y={y + 132} width={70} height={18} rx={4} fill="#ffd84d" {...l4} />
            </g>
          ))}
        </g>
      ))}
      <Pavimento c1="#d7dce3" c2="#c4cad3" piastrelle />
      <Vignetta />
    </g>
  );
}

function Banca() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#e8e2d6" />
      <path d="M 120 520 L 540 300 L 960 520 Z" fill="#d8cdb8" {...L} />
      <text x={540} y={480} textAnchor="middle" fill={LINEA} fontFamily="Anton, Impact, sans-serif" fontSize={84} letterSpacing={10}>BANCA</text>
      <rect x={140} y={520} width={800} height={40} fill="#cfc2aa" {...L} />
      {[190, 370, 550, 730, 870].map((x) => <rect key={x} x={x} y={560} width={60} height={560} fill="#efe7d8" {...L} />)}
      <rect x={60} y={1120} width={960} height={220} rx={12} fill="#7a5235" {...L} />
      <rect x={60} y={1120} width={960} height={30} fill="#946540" {...l4} />
      {[250, 540, 830].map((x) => <g key={x}><rect x={x - 90} y={940} width={180} height={180} fill="#bfe3f2" opacity={0.6} {...l4} /><text x={x} y={1040} textAnchor="middle" fontFamily="JetBrains Mono, monospace" fontSize={28} fill={LINEA}>SPORTELLO</text></g>)}
      <Pavimento c1="#cbbfa8" c2="#b7aa91" piastrelle />
      <Vignetta />
    </g>
  );
}

function Bar() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#5b3b2a" />
      {Array.from({ length: 10 }).map((_, i) => <rect key={i} x={i * 112} y={0} width={56} height={1100} fill="#674433" />)}
      <rect x={60} y={380} width={960} height={16} fill="#9c6b3e" {...l4} />
      <rect x={60} y={600} width={960} height={16} fill="#9c6b3e" {...l4} />
      {Array.from({ length: 12 }).map((_, i) => <rect key={i} x={90 + i * 78} y={260 + (i % 2) * 20} width={40} height={120 - (i % 2) * 20} rx={10} fill={["#2f6b3a", "#8a2b2b", "#c9a227", "#3b4f8a"][i % 4]} {...l4} />)}
      {Array.from({ length: 10 }).map((_, i) => <path key={i} d={`M ${110 + i * 92} 600 L ${150 + i * 92} 600 L ${144 + i * 92} 540 L ${116 + i * 92} 540 Z`} fill="#e9f3f7" {...l4} />)}
      {/* macchina del caffè */}
      <g transform="translate(700 760)">
        <rect width={300} height={260} rx={20} fill="#c9ccd1" {...L} />
        <rect x={20} y={20} width={260} height={60} rx={10} fill="#9aa0a8" {...l4} />
        {[70, 150, 230].map((x) => <rect key={x} x={x - 16} y={120} width={32} height={60} rx={6} fill="#555" {...l4} />)}
      </g>
      {/* bancone */}
      <rect x={0} y={1020} width={1080} height={80} fill="#a4693a" {...L} />
      <rect x={0} y={1100} width={1080} height={380} fill="#7a4a2a" {...L} />
      {[140, 400, 660, 920].map((x) => <rect key={x} x={x - 90} y={1150} width={180} height={280} rx={10} fill="#8b5a36" {...l4} />)}
      <g transform="translate(300 990)"><path d="M -30 0 L 30 0 L 24 34 L -24 34 Z" fill="#fff" {...l4} /><ellipse cx={0} cy={36} rx={50} ry={8} fill="#fff" {...l4} /></g>
      <Pavimento c1="#3d2a20" c2="#33231a" />
      <Vignetta />
    </g>
  );
}

function Casa() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#f0d9b5" />
      {Array.from({ length: 14 }).map((_, i) => <rect key={i} x={i * 80} y={0} width={40} height={1480} fill="#ecd1a7" />)}
      <Finestra x={620} y={380} w={320} h={400} cielo="#a8dcf7" />
      {/* quadro */}
      <rect x={140} y={430} width={300} height={220} fill="#fff" {...L} />
      <path d="M 160 620 L 240 520 L 300 590 L 350 540 L 420 620 Z" fill="#62b065" />
      <circle cx={380} cy={490} r={26} fill="#ffd84d" />
      {/* divano */}
      <rect x={80} y={1110} width={600} height={260} rx={40} fill="#6a4be0" {...L} />
      <rect x={110} y={1210} width={540} height={110} rx={24} fill="#7d61ea" {...l4} />
      <rect x={60} y={1170} width={80} height={210} rx={30} fill="#5b3fd6" {...L} />
      <rect x={620} y={1170} width={80} height={210} rx={30} fill="#5b3fd6" {...L} />
      <Pianta x={900} y={1440} s={1.1} />
      <Lampada x={360} luce={false} />
      <rect x={0} y={1380} width={1080} height={100} fill="#c45a3c" opacity={0.0} />
      <Pavimento c1="#c08a57" c2="#a9784a" />
      <ellipse cx={420} cy={1600} rx={360} ry={70} fill="#d65f4a" opacity={0.75} {...l4} />
      <Vignetta />
    </g>
  );
}

function Strada() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#a9dcf5" />
      <ellipse cx={240} cy={300} rx={120} ry={36} fill="#fff" />
      {[[0, 520, 360, "#e7a65b"], [360, 380, 360, "#f2c46d"], [720, 460, 360, "#d98b5f"]].map(([x, y, w, c], i) => (
        <g key={i}>
          <rect x={x as number} y={y as number} width={w as number} height={1480 - (y as number)} fill={c as string} {...L} />
          {Array.from({ length: 3 }).map((_, r) => [0, 1].map((k) => <g key={`${r}-${k}`}><rect x={(x as number) + 60 + k * 150} y={(y as number) + 80 + r * 230} width={90} height={140} fill="#7cc4e8" {...l4} /><rect x={(x as number) + 50 + k * 150} y={(y as number) + 80 + r * 230} width={20} height={140} fill="#3f7a4a" {...l4} /><rect x={(x as number) + 140 + k * 150} y={(y as number) + 80 + r * 230} width={20} height={140} fill="#3f7a4a" {...l4} /></g>))}
        </g>
      ))}
      <rect x={440} y={1180} width={200} height={300} rx={90} fill="#7a4a2a" {...L} />
      <Pianta x={300} y={1440} s={0.9} />
      <Pianta x={790} y={1440} s={0.9} />
      <Pavimento c1="#c9b79c" c2="#b4a184" piastrelle />
      <Vignetta />
    </g>
  );
}

function Concessionario() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#eef1f5" />
      <rect x={0} y={250} width={1080} height={110} fill="#1d1a24" {...L} />
      <text x={540} y={330} textAnchor="middle" fill="#fff" fontFamily="Anton, Impact, sans-serif" fontSize={70} letterSpacing={6}>AUTO NUOVE</text>
      {[120, 420, 720].map((x) => <rect key={x} x={x} y={420} width={240} height={520} fill="#cfe8f7" {...l4} />)}
      {/* auto */}
      <g transform="translate(540 1180)">
        <path d="M -420 120 L -420 40 Q -400 -10 -320 -20 L -200 -110 Q -150 -150 -40 -150 L 120 -150 Q 200 -150 260 -90 L 330 -20 Q 420 -10 430 50 L 430 120 Z" fill="#e0434f" {...L} />
        <path d="M -170 -24 L -110 -110 Q -80 -128 -30 -128 L -30 -24 Z" fill="#bfe3f2" {...l4} />
        <path d="M 10 -24 L 10 -128 L 110 -128 Q 170 -128 220 -70 L 260 -24 Z" fill="#bfe3f2" {...l4} />
        {[-260, 270].map((x) => <g key={x}><circle cx={x} cy={120} r={72} fill="#222" {...L} /><circle cx={x} cy={120} r={30} fill="#bbb" {...l4} /></g>)}
        <rect x={-60} y={-260} width={120} height={70} rx={8} fill="#ffd84d" {...l4} />
        <text x={0} y={-212} textAnchor="middle" fontFamily="Anton, Impact, sans-serif" fontSize={40} fill={LINEA}>€?</text>
      </g>
      <Pavimento c1="#dfe3ea" c2="#cfd4dc" piastrelle />
      <Vignetta />
    </g>
  );
}

function Ufficio() {
  return (
    <g>
      <rect width={1080} height={1920} fill="#dfe7ee" />
      <Finestra x={120} y={360} w={360} h={420} cielo="#9fd3f5" />
      <rect x={620} y={400} width={340} height={260} rx={8} fill="#fff" {...L} />
      <path d="M 650 620 L 730 560 L 800 590 L 880 470 L 930 500" fill="none" stroke="#e0434f" strokeWidth={9} strokeLinecap="round" />
      <rect x={60} y={1180} width={960} height={40} rx={8} fill="#8b6a4f" {...L} />
      <rect x={100} y={1220} width={30} height={260} fill="#6f5440" {...l4} />
      <rect x={950} y={1220} width={30} height={260} fill="#6f5440" {...l4} />
      <rect x={640} y={1020} width={260} height={160} rx={10} fill="#2b2f3a" {...L} />
      <rect x={656} y={1036} width={228} height={120} fill="#7fd0ff" />
      <Pianta x={220} y={1180} s={0.7} />
      <Pavimento c1="#9aa6b2" c2="#8b97a3" />
      <Vignetta />
    </g>
  );
}

export const SCENE: Record<string, () => React.ReactElement> = { carta: Carta, aeroporto: Aeroporto, cucina: Cucina, negozio: Negozio, banca: Banca, bar: Bar, casa: Casa, strada: Strada, concessionario: Concessionario, ufficio: Ufficio };
export type NomeScena = keyof typeof SCENE;

export const Scena: React.FC<{ nome: string; sfoca?: number }> = ({ nome, sfoca = 0 }) => {
  const S = SCENE[nome] ?? Carta;
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0, filter: sfoca ? `blur(${sfoca}px)` : undefined }}>
      <S />
    </svg>
  );
};
