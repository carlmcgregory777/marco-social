// I CONTI DI C (02/12/2026) — formato a costo zero: C alla scrivania (pose scontornate, niente labiale),
// voce narrante, contatore «SOLDI DI C», schede che si rivelano sulla voce, sottotitoli parola per parola,
// «Regola di C n.X» e chiusura a due posizioni + «Che ne dite?».
// Dati generati da produzione/conti-di-c/costruisci.py → src/contic-dati.ts
import React from "react";
import { AbsoluteFill, Audio, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ANTON, INTER, MANO, MONO, molla, VIOLA } from "./FormatC";
import { DATI_CONTIC } from "./contic-dati";

const FPS = 30;
const CREMA = "#f4ecdf";
const INCHIOSTRO = "#17141f";
const NAVY = "#15122a";
const ROSSO = "#e0434f";
const GIALLO = "#ffd84d";
const OUTRO = 1.6;

type Seg = { t: number; fino: number; p: string; s: any; soldi: number | null; tempo: string | null };
export type EpC = { id: string; n: number; parole: [number, string, number][]; segs: Seg[]; fine: number; cartella: string; titolo_cop: string[] };

export const durataContiC = (id: string) => Math.round((DATI_CONTIC[id].fine + OUTRO) * FPS);

const euro = (v: number, dec = 0) => {
  const [i, d] = Math.abs(v).toFixed(dec).split(".");
  return (v < 0 ? "−" : "") + i.replace(/\B(?=(\d{3})+(?!\d))/g, ".") + (d ? "," + d : "");
};

// ---------- testo con riquadri ----------
const Riga: React.FC<{ testo: string; size: number; colore?: string }> = ({ testo, size, colore = INCHIOSTRO }) => {
  const i = testo.search(/[*!]/);
  if (i < 0) return <span style={{ color: colore }}>{testo}</span>;
  const bg = testo[i] === "*" ? VIOLA : ROSSO;
  return (
    <span style={{ color: colore }}>
      {testo.slice(0, i)}
      <span style={{ background: bg, color: "#fff", padding: `0 ${size * 0.14}px`, borderRadius: size * 0.1, display: "inline-block", lineHeight: 1.02, transform: "rotate(-1.5deg)" }}>{testo.slice(i + 1)}</span>
    </span>
  );
};

const corpo = (righe: string[], base: number, larg = 1500) => {
  const max = Math.max(...righe.map((r) => r.replace(/[*!]/g, "").length));
  return Math.min(base, Math.floor(larg / Math.max(1, max)));
};

const Sopra: React.FC<{ children: React.ReactNode; y?: number; d: number }> = ({ children, y = 0, d }) => {
  const f = useCurrentFrame();
  const o = d <= 0 ? 1 : interpolate(f, [d, d + 6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: y, textAlign: "center", opacity: o }}>
      <span style={{ fontFamily: MONO, fontSize: 30, letterSpacing: 3, color: "#fff", background: INCHIOSTRO, padding: "8px 18px", borderRadius: 8, fontWeight: 700 }}>{children}</span>
    </div>
  );
};

// ---------- schede ----------
// zona schede: top 250 → 780 (530 px); «pieno» (regola, lati) usa tutto lo schermo
const ZT = 250;
const ZH = 540;

const entrata = (f: number, d: number, k = 0) => (d <= 0 && k === 0 ? 1 : molla(f, FPS, Math.max(d, 0) + k * 5, 12, 230));

const SchedaTit: React.FC<{ s: any; d: number }> = ({ s, d }) => {
  const f = useCurrentFrame();
  const size = corpo(s.righe, s.righe.length > 2 ? 118 : 150);
  return (
    <div style={{ position: "absolute", left: 30, right: 30, top: ZT, height: ZH }}>
      {s.sopra ? <Sopra d={d} y={20}>{s.sopra}</Sopra> : null}
      <div style={{ position: "absolute", left: 0, right: 0, top: 95, bottom: 0, display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", fontFamily: ANTON, fontSize: size, lineHeight: 1.08, textTransform: "uppercase", textAlign: "center" }}>
        {s.righe.map((r: string, k: number) => {
          const a = entrata(f, d, k);
          return (
            <div key={k} style={{ transform: `translateY(${(1 - a) * 70}px) scale(${0.75 + 0.25 * a})`, opacity: Math.min(1, a * 2) }}>
              <Riga testo={r} size={size} />
            </div>
          );
        })}
      </div>
    </div>
  );
};

const SchedaNum: React.FC<{ s: any; d: number; dur: number }> = ({ s, d, dur }) => {
  const f = useCurrentFrame();
  const a = entrata(f, d);
  const p = d <= 0 ? 1 : interpolate(f, [d, d + Math.min(26, dur * 0.6)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: (x) => 1 - Math.pow(1 - x, 3) });
  const dec = s.dec ?? 0;
  const testo = euro(s.val * p, dec) + (s.suf ?? "");
  const size = Math.min(230, Math.floor(1750 / testo.length));
  return (
    <div style={{ position: "absolute", left: 30, right: 30, top: ZT, height: ZH }}>
      {s.sopra ? <Sopra d={d} y={20}>{s.sopra}</Sopra> : null}
      <div style={{ position: "absolute", left: 0, right: 0, top: 120, textAlign: "center", fontFamily: ANTON, fontSize: size, color: s.rosso ? ROSSO : INCHIOSTRO, transform: `scale(${0.8 + 0.2 * a})` }}>
        <span style={{ borderBottom: `14px solid ${VIOLA}`, paddingBottom: 4 }}>{testo}</span>
      </div>
      {s.sotto ? <div style={{ position: "absolute", left: 0, right: 0, top: 140 + size * 1.4, textAlign: "center", fontFamily: MANO, fontSize: 70, color: VIOLA, opacity: p }}>{s.sotto}</div> : null}
    </div>
  );
};

const Carta: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <div style={{ background: "#fff", border: `5px solid ${INCHIOSTRO}`, borderRadius: 22, boxShadow: `10px 10px 0 ${INCHIOSTRO}`, ...style }}>{children}</div>
);

const SchedaVs: React.FC<{ s: any; d: number; dur: number }> = ({ s, d, dur }) => {
  const f = useCurrentFrame();
  const tb = d <= 0 ? 0 : d + Math.round(dur * 0.35);
  const col = (lato: "a" | "b", k: number, dd: number) => {
    const a = entrata(f, dd, 0);
    const ko = s.ko === lato && f >= tb + 12;
    const val = lato === "a" ? s.va : s.vb;
    const vSize = Math.min(110, Math.floor(820 / Math.max(4, val.length)));
    return (
      <div style={{ position: "absolute", top: 70, left: k === 0 ? 0 : 520, width: 480, transform: `translateY(${(1 - a) * 80}px) rotate(${k === 0 ? -2 : 2}deg)`, opacity: Math.min(1, a * 2) }}>
        <Carta style={{ height: 400, display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", padding: 20, background: ko ? "#fbe3e4" : "#fff" }}>
          <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 32, color: "#fff", background: k === 0 ? INCHIOSTRO : VIOLA, padding: "6px 14px", borderRadius: 8, textAlign: "center" }}>{lato === "a" ? s.a : s.b}</div>
          <div style={{ fontFamily: ANTON, fontSize: vSize, color: ko ? ROSSO : INCHIOSTRO, marginTop: 30, textAlign: "center", lineHeight: 1.05 }}>{val}</div>
        </Carta>
        {ko ? <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: ANTON, fontSize: 380, color: ROSSO, opacity: 0.85, transform: `scale(${molla(f, FPS, tb + 12, 9, 260)})` }}>✕</div> : null}
      </div>
    );
  };
  return (
    <div style={{ position: "absolute", left: 40, right: 40, top: ZT, height: ZH }}>
      {col("a", 0, d)}
      {col("b", 1, tb)}
      <div style={{ position: "absolute", left: 455, top: 225, width: 90, height: 90, borderRadius: 45, background: GIALLO, border: `5px solid ${INCHIOSTRO}`, fontFamily: ANTON, fontSize: 44, display: "flex", alignItems: "center", justifyContent: "center", color: INCHIOSTRO, zIndex: 3 }}>VS</div>
    </div>
  );
};

const SchedaLista: React.FC<{ s: any; d: number; dur: number }> = ({ s, d, dur }) => {
  const f = useCurrentFrame();
  const n = s.voci.length;
  const passo = Math.min(90, (ZH - 110) / n);
  const size = Math.min(78, Math.floor(1750 / Math.max(...s.voci.map((v: string) => v.length))));
  return (
    <div style={{ position: "absolute", left: 50, right: 50, top: ZT, height: ZH }}>
      {s.sopra ? <Sopra d={d} y={10}>{s.sopra}</Sopra> : null}
      {s.voci.map((v: string, k: number) => {
        const dk = d <= 0 && k === 0 ? 0 : d + Math.round((dur * 0.85 * k) / n);
        const a = f < dk ? 0 : entrata(f, dk);
        return (
          <div key={k} style={{ position: "absolute", left: 0, right: 0, top: 90 + k * passo, height: passo - 14, display: "flex", alignItems: "center", gap: 18, transform: `translateX(${(1 - a) * -200}px)`, opacity: Math.min(1, a * 2) }}>
            <div style={{ width: 58, height: 58, borderRadius: 12, background: VIOLA, color: "#fff", fontFamily: ANTON, fontSize: 38, display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}>{k + 1}</div>
            <div style={{ fontFamily: ANTON, fontSize: size, color: INCHIOSTRO, textTransform: "uppercase" }}>{v}</div>
          </div>
        );
      })}
    </div>
  );
};

const SchedaScontrino: React.FC<{ s: any; d: number; dur: number }> = ({ s, d, dur }) => {
  const f = useCurrentFrame();
  const a = entrata(f, d);
  const n = s.righe.length;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: ZT, height: ZH, display: "flex", justifyContent: "center" }}>
      <div style={{ width: 640, marginTop: 10, transform: `translateY(${(1 - a) * -300}px) rotate(-2deg)`, background: "#fffdf8", boxShadow: "0 16px 40px #0003", padding: "34px 44px 30px", fontFamily: MONO, color: INCHIOSTRO, clipPath: "polygon(0 0,100% 0,100% 96%,95% 100%,90% 96%,85% 100%,80% 96%,75% 100%,70% 96%,65% 100%,60% 96%,55% 100%,50% 96%,45% 100%,40% 96%,35% 100%,30% 96%,25% 100%,20% 96%,15% 100%,10% 96%,5% 100%,0 96%)" }}>
        <div style={{ textAlign: "center", fontWeight: 700, fontSize: 32, letterSpacing: 3 }}>{s.sopra}</div>
        <div style={{ borderTop: "3px dashed #0006", margin: "16px 0" }} />
        {s.righe.map(([voce, cifra]: [string, string], k: number) => {
          const dk = d <= 0 ? 0 : d + Math.round((dur * 0.6 * k) / Math.max(1, n));
          const o = f < dk ? 0 : 1;
          return (
            <div key={k} style={{ display: "flex", justifyContent: "space-between", fontSize: voce.length > 22 ? 26 : 36, margin: "8px 0", opacity: o }}>
              <span>{voce}</span>
              <span style={{ fontWeight: 700, whiteSpace: "nowrap", marginLeft: 16 }}>{cifra}</span>
            </div>
          );
        })}
        {s.tot ? (
          <>
            <div style={{ borderTop: "3px dashed #0006", margin: "16px 0" }} />
            <div style={{ display: "flex", justifyContent: "space-between", fontSize: 46, fontWeight: 700 }}>
              <span>TOTALE</span>
              <span style={{ background: VIOLA, color: "#fff", padding: "0 12px", borderRadius: 6 }}>{s.tot}</span>
            </div>
          </>
        ) : null}
      </div>
    </div>
  );
};

const SchedaBarre: React.FC<{ s: any; d: number; dur: number }> = ({ s, d, dur }) => {
  const f = useCurrentFrame();
  const voci = s.voci as [string, number, string][];
  const max = Math.max(...voci.map((v) => v[1]), 1);
  const n = voci.length;
  const passo = Math.min(125, (ZH - 100) / n);
  return (
    <div style={{ position: "absolute", left: 50, right: 50, top: ZT, height: ZH }}>
      {s.sopra ? <Sopra d={d} y={10}>{s.sopra}</Sopra> : null}
      {voci.map(([nome, val, colore], k) => {
        const dk = d <= 0 && k === 0 ? 0 : d + Math.round((dur * 0.8 * k) / n);
        const p = f < dk ? 0 : interpolate(f, [dk, dk + 22], [0, 1], { extrapolateRight: "clamp", easing: (x) => 1 - Math.pow(1 - x, 3) });
        const w = Math.max(0.02, val / max) * 700 * p;
        return (
          <div key={k} style={{ position: "absolute", left: 0, right: 0, top: 90 + k * passo, height: passo - 12, opacity: f < dk ? 0.15 : 1 }}>
            <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 28, color: INCHIOSTRO }}>{nome}</div>
            <div style={{ display: "flex", alignItems: "center", gap: 16, marginTop: 6 }}>
              <div style={{ width: w, height: Math.min(56, passo - 60), background: colore === "rosso" ? ROSSO : VIOLA, border: `4px solid ${INCHIOSTRO}`, borderRadius: 10 }} />
              <div style={{ fontFamily: ANTON, fontSize: 52, color: colore === "rosso" ? ROSSO : INCHIOSTRO }}>{f < dk ? "?" : euro(val * p) + (s.suf ?? (max > 100 ? " €" : ""))}</div>
            </div>
          </div>
        );
      })}
    </div>
  );
};

// ---------- schede a tutto schermo ----------
const SchedaRegola: React.FC<{ s: any; d: number }> = ({ s, d }) => {
  const f = useCurrentFrame();
  const a = entrata(f, d);
  const size = corpo(s.righe, 112, 1450);
  return (
    <AbsoluteFill style={{ background: NAVY, opacity: Math.min(1, a * 3) }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: 330, textAlign: "center", fontFamily: MONO, fontSize: 34, letterSpacing: 6, color: "#b9b2d9" }}>LA REGOLA DI C</div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 390, textAlign: "center", transform: `scale(${0.6 + 0.4 * a}) rotate(-2deg)` }}>
        <span style={{ fontFamily: ANTON, fontSize: 130, background: GIALLO, color: INCHIOSTRO, padding: "0 34px", borderRadius: 16, border: `6px solid #000` }}>REGOLA N. {s.n}</span>
      </div>
      <div style={{ position: "absolute", left: 50, right: 50, top: 640, textAlign: "center", fontFamily: ANTON, fontSize: size, lineHeight: 1.12, textTransform: "uppercase" }}>
        {s.righe.map((r: string, k: number) => {
          const b = entrata(f, d + 6, k);
          return (
            <div key={k} style={{ opacity: Math.min(1, b * 2), transform: `translateY(${(1 - b) * 50}px)` }}>
              <Riga testo={r} size={size} colore="#fff" />
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const SchedaLati: React.FC<{ s: any; d: number; dur: number; ultima: number }> = ({ s, d, dur, ultima }) => {
  const f = useCurrentFrame();
  const tb = d + Math.round(dur * 0.42);
  const tq = ultima;
  const bolla = (testo: string, dd: number, k: number) => {
    const a = f < dd ? 0 : entrata(f, dd);
    const size = Math.min(64, Math.floor(1350 / Math.max(14, testo.length)) + 18);
    return (
      <div style={{ position: "absolute", left: k === 0 ? 50 : 150, right: k === 0 ? 150 : 50, top: k === 0 ? 300 : 650, transform: `scale(${0.7 + 0.3 * a}) rotate(${k === 0 ? -2 : 2}deg)`, opacity: Math.min(1, a * 2) }}>
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 30, color: k === 0 ? INCHIOSTRO : VIOLA, marginBottom: 10, textAlign: k === 0 ? "left" : "right" }}>{k === 0 ? "DA UNA PARTE" : "DALL'ALTRA"}</div>
        <Carta style={{ padding: "28px 34px", background: k === 0 ? "#fff" : "#efeaff", borderColor: k === 0 ? INCHIOSTRO : VIOLA }}>
          <div style={{ fontFamily: ANTON, fontSize: size, color: INCHIOSTRO, lineHeight: 1.1, textTransform: "uppercase" }}>«{testo}»</div>
        </Carta>
      </div>
    );
  };
  const q = f < tq ? 0 : molla(f, FPS, tq, 9, 240);
  return (
    <AbsoluteFill>
      {bolla(s.a, d, 0)}
      {bolla(s.b, tb, 1)}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1060, textAlign: "center", transform: `scale(${q}) rotate(-3deg)` }}>
        <span style={{ fontFamily: ANTON, fontSize: 150, color: "#fff", background: VIOLA, padding: "0 36px", borderRadius: 18, boxShadow: `10px 10px 0 ${INCHIOSTRO}` }}>CHE NE DITE?</span>
      </div>
    </AbsoluteFill>
  );
};

// ---------- C ----------
const POSE: Record<string, string> = { tazza: "tazza", penna: "penna", cappello: "cappello", gesto: "gesto", largo: "largo", fermo: "penna" };

const C: React.FC<{ p: string; k: number; piccolo?: boolean }> = ({ p, k, piccolo }) => {
  const f = useCurrentFrame();
  const fermo = p === "fermo";
  const z = (fermo ? 2.1 : k % 2 === 0 ? 1.0 : 1.07) + 0.008 * Math.sin(f / 40);
  const top = piccolo ? 1180 : 760;
  return (
    <div style={{ position: "absolute", left: -210, width: 1500, top, height: 838, transform: `scale(${piccolo ? 0.6 : z})`, transformOrigin: fermo ? "50% 18%" : "50% 100%" }}>
      <Img src={staticFile(`contic/${POSE[p] ?? "penna"}.png`)} style={{ width: "100%", height: "100%" }} />
    </div>
  );
};

// ---------- HUD ----------
const Hud: React.FC<{ e: EpC; t: number }> = ({ e, t }) => {
  const f = useCurrentFrame();
  // valore del contatore: animato tra il valore precedente e quello del segmento corrente
  let prima = 0, ora = 0, t0 = 0;
  let tempo = "";
  for (const s of e.segs) {
    if (s.t > t) break;
    if (s.tempo) tempo = s.tempo;
    if (s.soldi !== null && s.soldi !== undefined) { prima = ora; ora = s.soldi; t0 = s.t; }
  }
  const p = interpolate(t, [t0, t0 + 0.8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const v = prima + (ora - prima) * p;
  const muove = p > 0 && p < 1;
  const colore = v < 0 ? ROSSO : v > 0 ? "#8ef0b0" : "#fff";
  return (
    <>
      <div style={{ position: "absolute", left: 40, top: 100, background: "#fff", border: `4px solid ${INCHIOSTRO}`, borderRadius: 14, padding: "8px 18px", fontFamily: MONO, fontWeight: 700 }}>
        <div style={{ fontSize: 20, color: "#777" }}>I CONTI DI C · #{e.n}</div>
        <div style={{ fontSize: 48, color: INCHIOSTRO }}>{tempo || "—"}</div>
      </div>
      <div style={{ position: "absolute", right: 40, top: 100, background: NAVY, border: `4px solid ${INCHIOSTRO}`, borderRadius: 14, padding: "8px 20px", fontFamily: MONO, fontWeight: 700, textAlign: "right", transform: `scale(${muove ? 1.06 : 1})` }}>
        <div style={{ fontSize: 20, color: GIALLO, letterSpacing: 2 }}>SOLDI DI C</div>
        <div style={{ fontSize: 54, color: colore }}>{euro(Math.round(v))} €</div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 8, background: VIOLA, transformOrigin: "0 0", transform: `scaleX(${Math.min(1, f / (e.fine * FPS))})` }} />
    </>
  );
};

// ---------- sottotitoli ----------
const Sottotitoli: React.FC<{ e: EpC; t: number; top: number }> = ({ e, t, top }) => {
  // gruppi di massimo 3 parole; evidenziata quella detta adesso
  const i = e.parole.findIndex((w, k) => w[0] <= t && (k === e.parole.length - 1 || e.parole[k + 1][0] > t));
  if (i < 0 || t > e.fine + 0.3) return null;
  const g0 = Math.floor(i / 3) * 3;
  const gruppo = e.parole.slice(g0, g0 + 3);
  const lung = gruppo.reduce((a, w) => a + w[1].length + 1, 0);
  const size = Math.min(76, Math.floor(1650 / Math.max(1, lung)));
  return (
    <div style={{ position: "absolute", left: 40, right: 40, top, textAlign: "center", fontFamily: ANTON, fontSize: size, textTransform: "uppercase", lineHeight: 1.1 }}>
      {gruppo.map((w, k) => (
        <span key={k} style={{ color: g0 + k === i ? GIALLO : "#fff", WebkitTextStroke: `10px ${INCHIOSTRO}`, paintOrder: "stroke fill", marginRight: 18 }}>{w[1]}</span>
      ))}
    </div>
  );
};

// ---------- reel ----------
export const ContiC: React.FC<{ id: string }> = ({ id }) => {
  const e = DATI_CONTIC[id] as EpC;
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  let k = 0;
  for (let j = 0; j < e.segs.length; j++) if (e.segs[j].t <= t) k = j;
  const seg = e.segs[k];
  // scheda attiva: l'ultima definita fino a qui
  let ks = 0;
  for (let j = 0; j <= k; j++) if (e.segs[j].s) ks = j;
  // fine della scheda = inizio della scheda successiva
  let fineScheda = e.fine;
  for (let j = ks + 1; j < e.segs.length; j++) if (e.segs[j].s) { fineScheda = e.segs[j].t; break; }
  const sc = e.segs[ks].s;
  const d = ks === 0 ? 0 : Math.round(e.segs[ks].t * FPS);
  const dur = Math.round((fineScheda - e.segs[ks].t) * FPS);
  // posa: l'ultima definita
  let posa = "penna";
  for (let j = 0; j <= k; j++) if (e.segs[j].p) posa = e.segs[j].p;
  const pieno = sc && (sc.t === "regola" || sc.t === "lati");
  const ultima = Math.round(((e.parole.filter((w) => /dite/i.test(w[1])).pop()?.[0] ?? e.fine - 0.6) - 0.15) * FPS);

  return (
    <AbsoluteFill style={{ background: CREMA, overflow: "hidden" }}>
      <AbsoluteFill style={{ backgroundImage: "radial-gradient(#0000000d 2px, transparent 2px)", backgroundSize: "34px 34px" }} />
      {sc?.t === "regola" ? null : <C p={posa} k={k} piccolo={!!pieno} />}
      {sc?.t === "tit" ? <SchedaTit s={sc} d={d} /> : null}
      {sc?.t === "num" ? <SchedaNum s={sc} d={d} dur={dur} /> : null}
      {sc?.t === "vs" ? <SchedaVs s={sc} d={d} dur={dur} /> : null}
      {sc?.t === "lista" ? <SchedaLista s={sc} d={d} dur={dur} /> : null}
      {sc?.t === "scontrino" ? <SchedaScontrino s={sc} d={d} dur={dur} /> : null}
      {sc?.t === "barre" ? <SchedaBarre s={sc} d={d} dur={dur} /> : null}
      {sc?.t === "regola" ? <SchedaRegola s={sc} d={d} /> : null}
      {sc?.t === "lati" ? <SchedaLati s={sc} d={d} dur={dur} ultima={ultima} /> : null}
      {sc?.t === "regola" ? null : <Hud e={e} t={t} />}
      <Sottotitoli e={e} t={t} top={sc?.t === "regola" ? 1320 : 1500} />
      <div style={{ position: "absolute", right: 40, bottom: 250, fontFamily: INTER, fontSize: 22, color: "#0007" }}>{seg && t < 4 ? "simulazione · numeri tondi · voce AI" : ""}</div>
      <Audio src={staticFile(`${e.cartella}/mix.wav`)} />
    </AbsoluteFill>
  );
};

// ---------- copertina 1080×1920 (titolo dentro il ritaglio 4:5: y 285 → 1635) ----------
export const CoverContiC: React.FC<{ id: string }> = ({ id }) => {
  const e = DATI_CONTIC[id] as EpC;
  const righe = e.titolo_cop;
  const size = corpo(righe, 190, 2000);
  return (
    <AbsoluteFill style={{ background: CREMA }}>
      <AbsoluteFill style={{ backgroundImage: "radial-gradient(#0000000d 2px, transparent 2px)", backgroundSize: "34px 34px" }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 330, textAlign: "center" }}>
        <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: 36, color: "#fff", background: NAVY, padding: "10px 22px", borderRadius: 10, letterSpacing: 3 }}>I CONTI DI C · #{e.n}</span>
      </div>
      <div style={{ position: "absolute", left: 40, right: 40, top: 430, textAlign: "center", fontFamily: ANTON, fontSize: size, lineHeight: 1.1, textTransform: "uppercase" }}>
        {righe.map((r, k) => (
          <div key={k}><Riga testo={r} size={size} /></div>
        ))}
      </div>
      <div style={{ position: "absolute", left: -210, width: 1500, top: 830, height: 838, transform: "scale(1.2)", transformOrigin: "50% 100%" }}>
        <Img src={staticFile(`contic/${["tazza", "penna", "gesto", "cappello"][e.n % 4]}.png`)} style={{ width: "100%", height: "100%" }} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1690, textAlign: "center", fontFamily: MONO, fontSize: 30, color: "#0008" }}>@cthe.trader</div>
    </AbsoluteFill>
  );
};
