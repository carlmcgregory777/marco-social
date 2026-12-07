// I CONTI DI C — versione cartone (02/12/2026, dopo il no di Marco alla v1).
// C disegnato nel codice, scene disegnate, oggetti e grafiche che entrano sulla voce, una parola gialla alla volta,
// passi numerati, lavagna di riepilogo, sondaggio SÌ/NO. Dati: produzione/conti-di-c/v2/costruisci2.py → cc2-dati.ts
import React from "react";
import { AbsoluteFill, Audio, interpolate, staticFile, useCurrentFrame } from "remotion";
import { ANTON, INTER, MANO, MONO, VIOLA } from "../FormatC";
import { DATI_CC2 } from "./cc2-dati";
import { PersonaggioC, POSE, mixPosa, Posa, Espr, LINEA } from "./PersonaggioC";
import { Scena } from "./Scene";

const FPS = 30;
const GIALLO = "#ffd84d";
const ROSSO = "#e0434f";
const VERDE = "#2fa84f";
const OUTRO = 1.8;

export type El = { k: string; t: number; [x: string]: any };
export type Beat = {
  t: number; fino: number; scena: string; posa: Posa; espr: Espr; c?: string; parla?: boolean; guarda?: number;
  el: El[]; cont?: { label: string; val: number; suf?: string; dec?: number } | null; chips?: { t: string; ok?: boolean; no?: boolean }[];
};
export type Reel = { id: string; n: number; titolo: string; parole: [number, number, string, number][]; beats: Beat[]; fine: number; cartella: string; cop: any };

export const durataCC2 = (id: string) => Math.round((DATI_CC2[id].fine + OUTRO) * FPS);

const euro = (v: number, dec = 0) => {
  const [i, d] = Math.abs(v).toFixed(dec).split(".");
  return (v < 0 ? "−" : "") + i.replace(/\B(?=(\d{3})+(?!\d))/g, ".") + (d ? "," + d : "");
};
const molla = (f: number, d = 0, dur = 10) => {
  const x = Math.max(0, Math.min(1, (f - d) / dur));
  return 1 - Math.pow(1 - x, 3) * Math.cos(x * 4.2);
};
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: (x) => 1 - Math.pow(1 - x, 3) });

// testo con *parola* evidenziata in viola e !parola in rosso
const Ev: React.FC<{ s: string }> = ({ s }) => {
  const parti = s.split(/(\*[^*]+\*|![^!]+!)/g).filter(Boolean);
  return (
    <>
      {parti.map((p, i) => {
        if (p.startsWith("*") || p.startsWith("!")) {
          const bg = p[0] === "*" ? VIOLA : ROSSO;
          return <span key={i} style={{ background: bg, color: "#fff", padding: "0 0.14em", borderRadius: "0.1em", display: "inline-block", transform: "rotate(-1.5deg)", margin: "0 0.05em" }}>{p.slice(1, -1)}</span>;
        }
        return <span key={i}>{p}</span>;
      })}
    </>
  );
};

const ombra = "0 10px 0 rgba(36,27,47,0.9)";
const box: React.CSSProperties = { background: "#fff", border: `6px solid ${LINEA}`, borderRadius: 22, boxShadow: ombra };

// ---------------- elementi grafici ----------------
function Elemento({ e, f }: { e: El; f: number }) {
  const d = e.t * FPS;
  const a = molla(f, d, 12);
  const vis = f >= d;
  if (!vis) return null;
  switch (e.k) {
    case "titolo": {
      const size = e.size ?? 118;
      return (
        <div style={{ position: "absolute", left: 50, right: 50, top: e.y ?? 300, textAlign: "center", fontFamily: ANTON, fontSize: size, lineHeight: 1.08, color: e.col ?? LINEA, textTransform: "uppercase", transform: `scale(${0.6 + 0.4 * a})`, opacity: Math.min(1, a * 2), textShadow: e.ombra ? "0 6px 0 rgba(255,255,255,0.8)" : undefined }}>
          {(e.righe as string[]).map((r, i) => <div key={i}><Ev s={r} /></div>)}
        </div>
      );
    }
    case "num": {
      const p = ease(f, d, d + (e.conta ?? 22));
      const v = (e.da ?? 0) + ((e.val as number) - (e.da ?? 0)) * p;
      const testo = (e.pre ?? "") + euro(v, e.dec ?? 0) + (e.suf ?? "");
      const size = Math.min((e.size ?? 200) * 1.15, Math.floor(1900 / Math.max(4, testo.length)));
      return (
        <div style={{ position: "absolute", left: 0, right: 0, top: e.y ?? 330, textAlign: "center", transform: `scale(${0.5 + 0.5 * a}) rotate(${(1 - a) * -6}deg)` }}>
          {e.sopra && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 40, color: "#fff", background: LINEA, display: "inline-block", padding: "6px 18px", borderRadius: 10, marginBottom: 14 }}>{e.sopra}</div>}
          <div style={{ fontFamily: ANTON, fontSize: size, lineHeight: 1, color: e.col === "rosso" ? ROSSO : e.col === "verde" ? VERDE : LINEA, WebkitTextStroke: "0px", textShadow: "0 8px 0 rgba(255,255,255,0.9)" }}>{testo}</div>
          {e.sotto && <div style={{ fontFamily: MANO, fontSize: 76, color: VIOLA, marginTop: 6 }}>{e.sotto}</div>}
        </div>
      );
    }
    case "cartello": {
      // cartello appeso con PASSO n
      const sw = Math.sin((f - d) / 9) * Math.exp(-(f - d) / 30) * 8;
      return (
        <div style={{ position: "absolute", left: 0, right: 0, top: (e.y ?? 250) - 260 + 260 * a, display: "flex", justifyContent: "center" }}>
          <div style={{ transformOrigin: "50% -120px", transform: `rotate(${sw}deg)`, position: "relative" }}>
            <div style={{ position: "absolute", left: 60, top: -130, width: 5, height: 130, background: LINEA }} />
            <div style={{ position: "absolute", right: 60, top: -130, width: 5, height: 130, background: LINEA }} />
            <div style={{ ...box, background: "#c9894e", borderColor: LINEA, padding: "14px 40px", textAlign: "center", minWidth: 520 }}>
              {e.sopra && <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 34, color: "#fff3d6" }}>{e.sopra}</div>}
              <div style={{ fontFamily: ANTON, fontSize: 82, color: "#fff", textTransform: "uppercase", letterSpacing: 1 }}>{e.testo}</div>
            </div>
          </div>
        </div>
      );
    }
    case "emoji": {
      const anim = e.anim ?? "pop";
      let tr = `scale(${a})`;
      if (anim === "cade") tr = `translateY(${(1 - ease(f, d, d + 14)) * -900}px) rotate(${(1 - ease(f, d, d + 14)) * 40}deg)`;
      if (anim === "pulsa") tr = `scale(${a * (1 + 0.06 * Math.sin((f - d) / 4))})`;
      if (anim === "gira") tr = `scale(${a}) rotate(${(f - d) * 3}deg)`;
      if (anim === "trema") tr = `scale(${a}) translateX(${Math.sin((f - d) * 1.7) * 6}px)`;
      return <div style={{ position: "absolute", left: (e.x ?? 540) - (e.s ?? 220) / 2, top: (e.y ?? 560) - (e.s ?? 220) / 2, width: e.s ?? 220, height: e.s ?? 220, fontSize: (e.s ?? 220) * 0.85, lineHeight: 1, textAlign: "center", transform: tr, filter: "drop-shadow(0 8px 0 rgba(36,27,47,0.35))" }}>{e.e}</div>;
    }
    case "etichetta": {
      return (
        <div style={{ position: "absolute", left: (e.x ?? 540), top: e.y ?? 700, transform: `translateX(-50%) scale(${a}) rotate(${e.rot ?? -3}deg)` }}>
          <div style={{ ...box, background: e.col === "rosso" ? ROSSO : e.col === "verde" ? VERDE : e.col === "viola" ? VIOLA : e.col === "giallo" ? GIALLO : "#fff", color: ["rosso", "verde", "viola"].includes(e.col) ? "#fff" : LINEA, fontFamily: ANTON, fontSize: (e.size ?? 60) * 1.25, padding: "10px 30px", textTransform: "uppercase", whiteSpace: "nowrap" }}>
            {e.ok && "✓ "}{e.no && "✗ "}<Ev s={e.testo} />
          </div>
        </div>
      );
    }
    case "timbro": {
      const s = 2.4 - 1.4 * ease(f, d, d + 7);
      return <div style={{ position: "absolute", left: 0, right: 0, top: e.y ?? 560, textAlign: "center", transform: `scale(${s}) rotate(-10deg)`, opacity: ease(f, d, d + 5) }}>
        <span style={{ fontFamily: ANTON, fontSize: e.size ?? 150, color: e.col === "verde" ? VERDE : ROSSO, border: `12px solid ${e.col === "verde" ? VERDE : ROSSO}`, borderRadius: 24, padding: "0 30px", background: "rgba(255,255,255,0.85)" }}>{e.testo}</span>
      </div>;
    }
    case "lista": {
      // pannello a passi: ogni voce entra al suo tempo (tv)
      return (
        <div style={{ position: "absolute", left: 70, right: 70, top: e.y ?? 270, ...box, background: "rgba(29,26,36,0.94)", padding: "30px 40px", transform: `scale(${0.9 + 0.1 * a})`, opacity: Math.min(1, a * 2) }}>
          <div style={{ fontFamily: ANTON, fontSize: 84, color: "#fff", textAlign: "center", marginBottom: 12 }}><Ev s={e.titolo} /></div>
          {(e.voci as { s: string; t: number; nota?: string }[]).map((v, i) => {
            const vd = v.t * FPS;
            const on = f >= vd;
            const k = molla(f, vd, 10);
            return (
              <div key={i} style={{ display: "flex", alignItems: "flex-start", gap: 22, margin: "16px 0", opacity: on ? 1 : 0.25 }}>
                <div style={{ width: 58, height: 58, borderRadius: 12, border: "5px solid #fff", background: on ? GIALLO : "transparent", flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: ANTON, fontSize: 46, color: LINEA, transform: `scale(${on ? k : 1})` }}>{on ? "✓" : ""}</div>
                <div>
                  <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 58, color: "#fff", lineHeight: 1.15 }}>{i + 1}. <Ev s={v.s} /></div>
                  {v.nota && on && <div style={{ fontFamily: MONO, fontSize: 32, color: GIALLO, marginTop: 4 }}>{v.nota}</div>}
                </div>
              </div>
            );
          })}
        </div>
      );
    }
    case "lavagna": {
      return (
        <div style={{ position: "absolute", left: 60, right: 60, top: e.y ?? 260, background: "#2e4a3a", border: "18px solid #8a5a33", borderRadius: 18, padding: "34px 44px", boxShadow: ombra, transform: `scale(${a})`, transformOrigin: "50% 0" }}>
          <div style={{ fontFamily: MANO, fontSize: 80, color: "#fff", borderBottom: "4px dashed rgba(255,255,255,0.5)", paddingBottom: 6, marginBottom: 10 }}>{e.titolo} ✓</div>
          {(e.voci as { s: string; t: number }[]).map((v, i) => f >= v.t * FPS && (
            <div key={i} style={{ fontFamily: MANO, fontSize: 68, color: i === e.voci.length - 1 && e.ultimaGialla ? GIALLO : "#f3f3e8", lineHeight: 1.25, opacity: ease(f, v.t * FPS, v.t * FPS + 6) }}>{e.numeri === false ? "→ " : `${i + 1}. `}{v.s}</div>
          ))}
        </div>
      );
    }
    case "scontrino": {
      const righe = e.righe as { s: string; v: string; t: number; rosso?: boolean }[];
      return (
        <div style={{ position: "absolute", left: 90, right: 90, top: e.y ?? 250, background: "#fffdf6", border: `5px solid ${LINEA}`, padding: "26px 34px 40px", boxShadow: ombra, transform: `translateY(${(1 - a) * -300}px) rotate(1.5deg)`, fontFamily: MONO }}>
          <div style={{ textAlign: "center", fontWeight: 700, fontSize: 48, marginBottom: 14 }}>{e.titolo}</div>
          {righe.map((r, i) => f >= r.t * FPS && (
            <div key={i} style={{ display: "flex", justifyContent: "space-between", fontSize: 50, padding: "6px 0", borderBottom: "3px dotted #bbb", color: r.rosso ? ROSSO : LINEA, fontWeight: r.rosso ? 700 : 400 }}><span>{r.s}</span><span>{r.v}</span></div>
          ))}
          {e.tot && f >= e.tot.t * FPS && <div style={{ display: "flex", justifyContent: "space-between", fontSize: 70, fontWeight: 800, marginTop: 14, color: e.tot.rosso ? ROSSO : LINEA }}><span>{e.tot.s}</span><span>{e.tot.v}</span></div>}
        </div>
      );
    }
    case "barre": {
      const voci = e.voci as { s: string; v: number; col?: string; t: number }[];
      const max = Math.max(...voci.map((x) => x.v));
      return (
        <div style={{ position: "absolute", left: 70, right: 70, top: e.y ?? 290, ...box, padding: "26px 34px", opacity: Math.min(1, a * 2) }}>
          {e.titolo && <div style={{ fontFamily: ANTON, fontSize: 70, textAlign: "center", marginBottom: 10 }}><Ev s={e.titolo} /></div>}
          {voci.map((x, i) => {
            const p = ease(f, x.t * FPS, x.t * FPS + 18);
            return (
              <div key={i} style={{ margin: "14px 0", opacity: f >= x.t * FPS ? 1 : 0.15 }}>
                <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 46 }}>{x.s}</div>
                <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                  <div style={{ height: 64, width: `${(x.v / max) * 66 * p}%`, background: x.col === "rosso" ? ROSSO : x.col === "verde" ? VERDE : VIOLA, border: `4px solid ${LINEA}`, borderRadius: 10 }} />
                  {f >= x.t * FPS && <div style={{ fontFamily: ANTON, fontSize: 64 }}>{euro(x.v * p)} €</div>}
                </div>
              </div>
            );
          })}
        </div>
      );
    }
    case "vs": {
      const lato = (s: string, v: string | undefined, col: string, i: number) => (
        <div style={{ flex: 1, ...box, background: col, padding: "20px 14px", textAlign: "center", transform: `translateX(${(1 - a) * (i ? 500 : -500)}px)` }}>
          <div style={{ fontFamily: ANTON, fontSize: 66, color: "#fff", textTransform: "uppercase" }}>{s}</div>
          {v && <div style={{ fontFamily: ANTON, fontSize: 100, color: GIALLO }}>{v}</div>}
        </div>
      );
      return <div style={{ position: "absolute", left: 50, right: 50, top: e.y ?? 300, display: "flex", gap: 30, alignItems: "center" }}>
        {lato(e.sx, e.va, VIOLA, 0)}
        <div style={{ fontFamily: ANTON, fontSize: 80, color: LINEA }}>VS</div>
        {lato(e.dx, e.vb, e.brosso ? ROSSO : "#3a3544", 1)}
      </div>;
    }
    case "sondaggio": {
      return (
        <AbsoluteFill style={{ opacity: ease(f, d, d + 8) }}>
          <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: "50%", background: "#d7f0d9" }} />
          <div style={{ position: "absolute", right: 0, top: 0, bottom: 0, width: "50%", background: "#f6d5d5" }} />
          <div style={{ position: "absolute", left: 535, top: 0, bottom: 0, width: 10, background: LINEA, opacity: 0.4 }} />
          <div style={{ position: "absolute", top: 300, left: 0, right: 0, textAlign: "center" }}><span style={{ ...box, fontFamily: ANTON, fontSize: 64, padding: "8px 30px", textTransform: "uppercase" }}>{e.domanda}</span></div>
          <div style={{ position: "absolute", top: 480, left: 0, width: "50%", textAlign: "center", fontFamily: ANTON, fontSize: 220, color: VERDE, transform: `scale(${molla(f, d + 6, 10)})` }}>{e.sx ?? "SÌ"}</div>
          <div style={{ position: "absolute", top: 480, right: 0, width: "50%", textAlign: "center", fontFamily: ANTON, fontSize: 220, color: ROSSO, transform: `scale(${molla(f, d + 12, 10)})` }}>{e.dx ?? "NO"}</div>
        </AbsoluteFill>
      );
    }
    case "flash": {
      const k = 1 - ease(f, d, d + 8);
      return <AbsoluteFill style={{ background: "#fff", opacity: k * 0.8 }} />;
    }
    case "raggi": {
      // raggi dietro a C (momento «wow»)
      return (
        <div style={{ position: "absolute", left: 540 - 900, top: 1250 - 900, width: 1800, height: 1800, transform: `rotate(${(f - d) * 0.6}deg) scale(${a})`, opacity: 0.55 }}>
          <svg viewBox="-100 -100 200 200" width="100%" height="100%">{Array.from({ length: 16 }).map((_, i) => <path key={i} d={`M 0 0 L ${100 * Math.cos((i * 2 * Math.PI) / 16)} ${100 * Math.sin((i * 2 * Math.PI) / 16)} L ${100 * Math.cos(((i + 0.5) * 2 * Math.PI) / 16)} ${100 * Math.sin(((i + 0.5) * 2 * Math.PI) / 16)} Z`} fill={i % 2 ? GIALLO : "#fff3c4"} />)}</svg>
        </div>
      );
    }
    default:
      return null;
  }
}

// ---------------- HUD in alto ----------------
function Contatore({ c, f, t0 }: { c: NonNullable<Beat["cont"]>; f: number; t0: number }) {
  return (
    <div style={{ position: "absolute", top: 110, left: "50%", transform: "translateX(-50%)", display: "flex", alignItems: "center", gap: 16, whiteSpace: "nowrap", background: "#fff", border: `6px solid ${LINEA}`, borderRadius: 20, padding: "8px 10px 8px 24px", boxShadow: "0 7px 0 rgba(36,27,47,0.9)" }}>
      <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: 36, color: LINEA }}>{c.label}</span>
      <span style={{ fontFamily: ANTON, fontSize: 66, color: "#fff", background: c.val < 0 ? ROSSO : LINEA, borderRadius: 12, padding: "0 18px", whiteSpace: "nowrap" }}>{euro(c.val, c.dec ?? 0)}{c.suf ?? " €"}</span>
    </div>
  );
}

// ---------------- composizione ----------------
export const ContiC2: React.FC<{ id: string; largo?: boolean }> = ({ id, largo = false }) => {
  const R: Reel = DATI_CC2[id];
  const f = useCurrentFrame();
  const t = f / FPS;
  let bi = R.beats.findIndex((b) => t < b.fino);
  if (bi < 0) bi = R.beats.length - 1;
  const B = R.beats[bi];
  const prec = R.beats[bi - 1];
  const fb = B.t * FPS;
  const k = ease(f, fb, fb + 7);
  const posa = prec && prec.posa !== B.posa ? mixPosa(POSE[prec.posa], POSE[B.posa], molla(f, fb, 12)) : POSE[B.posa];

  // contatore: animato fra il valore precedente e questo
  const cAtt = B.cont ?? R.beats.slice(0, bi).reverse().find((b) => b.cont)?.cont ?? null;
  const cPrec = R.beats.slice(0, bi).reverse().find((b) => b.cont && b !== B)?.cont;
  const cont = cAtt && B.cont && cPrec ? { ...cAtt, val: cPrec.val + (cAtt.val - cPrec.val) * ease(f, fb, fb + 20) } : cAtt;

  // bocca: si muove solo quando parla C
  const parola = R.parole.find((p) => t >= p[0] && t < p[1] + 0.05);
  const parlaC = parola && parola[3] === 1;
  const apre = parlaC ? 0.35 + 0.65 * Math.abs(Math.sin(f * 0.9)) : 0;
  const blink = (f % 97) < 4 ? 1 : 0;

  // inquadratura di C
  // C grande, a mezzo busto: «destra» e «sinistra» diventano «piccolo» (C di lato, in basso, quando c'è una grafica alta)
  const norm = (c?: string) => { const x = c ?? "centro"; if (["destra", "sinistra"].includes(x)) return "piccolo"; return largo && x === "piccolo" ? "centro" : x; };
  const INQ: Record<string, number[]> = { centro: [540, 2080, 1.3], piccolo: [880, 2120, 0.82], grande: [540, 2930, 2.15], via: [540, 3200, 1.3] };
  const pos = norm(B.c);
  const tgt = INQ[pos] ?? INQ.centro;
  const kc = molla(f, fb, 14); // arriva con un piccolo rimbalzo
  const pp = prec ? INQ[norm(prec.c)] ?? tgt : tgt;
  let cx = pp[0] + (tgt[0] - pp[0]) * kc, cy = pp[1] + (tgt[1] - pp[1]) * kc;
  // 03/12 Marco: «troppo statico» → dentro ogni beat la camera taglia ogni ~1,7 s (stacco secco),
  // C si sposta di lato a ogni taglio, e sulle parole con numeri c'è un colpo di zoom
  const TAGLIO = 1.7 * FPS;
  const sc = Math.floor(Math.max(0, f - fb) / TAGLIO);
  const fsc = fb + sc * TAGLIO;
  const INQUADRI = [{ z: 1, dx: 0 }, { z: 1.22, dx: -70 }, { z: 1.1, dx: 90 }, { z: 1.38, dx: 0 }, { z: 1.06, dx: -110 }];
  const iq = INQUADRI[(bi * 2 + sc) % INQUADRI.length];
  const iqPrec = INQUADRI[(bi * 2 + sc - 1 + INQUADRI.length) % INQUADRI.length];
  const kq = sc === 0 ? 1 : molla(f, fsc, 6);
  const ridotto = pos === "grande" ? 0.35 : 1;
  const zoomTaglio = 1 + ((sc === 0 ? 1 : iqPrec.z + (iq.z - iqPrec.z) * kq) - 1) * ridotto;
  if (pos !== "via") cx += ((sc === 0 ? 0 : iqPrec.dx + (iq.dx - iqPrec.dx) * kq) + Math.sin(f / 37) * 35) * ridotto;
  const cs = pp[2] + (tgt[2] - pp[2]) * kc;
  // cambio di scena: C entra di corsa da un lato
  if (prec && prec.scena !== B.scena && pos !== "grande") cx += (1 - ease(f, fb, fb + 11)) * (bi % 2 ? 900 : -900);
  const H = 820 * cs;
  const salto = Math.sin(Math.min(1, (f - fb) / 9) * Math.PI) * 26; // saltello a ogni cambio
  // camera: ogni beat un'inquadratura diversa, con una lenta spinta in avanti e uno scossone sulle sorprese
  const durB = Math.max(1, (B.fino - B.t) * FPS);
  const zoomBase = pos === "grande" ? 1 : [1, 1.1, 1.04][bi % 3];
  const parolaOra = R.parole.find((p) => t >= p[0] && t < p[1] + 0.1);
  const pugno = parolaOra && /[0-9€%]/.test(parolaOra[2]) ? 1 + 0.07 * (1 - ease(f, parolaOra[0] * FPS, parolaOra[0] * FPS + 10)) : 1;
  const fermo = B.el.some((e) => e.k === "sondaggio"); // il sondaggio sta nel palco: niente zoom, sennò la domanda finisce sotto il contatore
  const zoomCut = fermo ? 1 : zoomBase * zoomTaglio * pugno * (1 + 0.05 * Math.min(1, (f - fb) / durB)) * (1 + 0.06 * (1 - ease(f, fb, fb + 8))) * (sc > 0 ? 1 + 0.04 * (1 - ease(f, fsc, fsc + 6)) : 1);
  const scossa = B.espr === "shock" || B.el.some((e) => e.k === "flash" || e.k === "timbro") ? Math.exp(-(f - fb) / 6) : 0;
  const shX = Math.sin(f * 2.3) * 22 * scossa, shY = Math.cos(f * 3.1) * 16 * scossa;

  const parolaMostra = R.parole.filter((p) => t >= p[0] - 0.02).slice(-1)[0];
  const parolaTesto = parolaMostra && t < parolaMostra[1] + 0.35 ? parolaMostra[2] : "";

  const fineVoce = R.fine;
  const outro = t > fineVoce;

  // le mani non stanno mai ferme: piccoli gesti, più ampi quando parla C
  const amp = parlaC ? 16 : 8;
  const gesto = { ...posa, l: [posa.l[0] + Math.sin(f / 11) * amp * 0.6, posa.l[1] + Math.cos(f / 13) * amp * 0.5] as [number, number], r: [posa.r[0] + Math.sin(f / 7) * amp, posa.r[1] + Math.cos(f / 9) * amp] as [number, number] };
  const conGrafica = B.el.some((e) => !["flash", "raggi", "emoji"].includes(e.k) && f >= e.t * FPS);
  const sfondoSfocato = conGrafica ? 7 : 0;
  const personaggio = pos !== "via" && (
    <div style={{ position: "absolute", left: cx - H * 0.2778, top: cy - H - salto, width: H * 0.5556, height: H }}>
      <PersonaggioC posa={gesto} posaNome={k < 0.5 && prec ? prec.posa : B.posa} espr={B.espr} apre={apre} chiusi={blink} guarda={B.guarda ?? 0} respiro={Math.sin(f / 18)} saluto={f / 3}
        testa={Math.sin(f / 23) * 3 + (parlaC ? Math.sin(f / 5) * 4 : 0) + Math.sin(Math.min(1, (f - fb) / 10) * Math.PI) * (bi % 2 ? 7 : -7)} />
    </div>
  );
  const fondo = B.el.filter((e) => e.k === "raggi" || e.k === "sondaggio").map((e, i) => <Elemento key={`r${i}`} e={e} f={f} />);
  const elementi = B.el.filter((e) => e.k !== "raggi" && e.k !== "sondaggio").map((e, i) => <Elemento key={i} e={e} f={f} />);
  const parolaEl = parolaTesto && !outro ? (
    <div style={{ position: "absolute", left: 0, right: 0, top: pos === "grande" ? 900 : 1540, textAlign: "center", transform: `scale(${1 + 0.25 * (1 - ease(f, parolaMostra[0] * FPS, parolaMostra[0] * FPS + 4))})` }}>
      <span style={{ fontFamily: ANTON, fontSize: Math.min(140, 1600 / Math.max(3, parolaTesto.length)), color: parlaC ? "#fff" : GIALLO, WebkitTextStroke: `14px ${LINEA}`, paintOrder: "stroke fill", textTransform: "uppercase", letterSpacing: 1 }}>{parolaTesto}</span>
    </div>
  ) : null;

  if (largo) {
    // 16:9 (YouTube): a sinistra la «lavagna» con gli elementi, a destra il palco con la scena e C
    return (
      <AbsoluteFill style={{ background: "#f4ecdf", overflow: "hidden" }}>
        <Scena nome="carta" />
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1080, overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 0, top: -100, width: 1080, height: 1920, transform: `scale(${zoomCut})` }}>
            {fondo}
            {elementi}
          </div>
        </div>
        <div style={{ position: "absolute", left: 1080, top: 0, width: 840, height: 1080, overflow: "hidden", borderLeft: `8px solid ${LINEA}` }}>
          <div style={{ position: "absolute", left: -120, top: -760, width: 1080, height: 1920, transform: `translate(${shX}px, ${shY}px) scale(${zoomCut})`, transformOrigin: "540px 1300px" }}>
            <Scena nome={B.scena} sfoca={0} />
            {personaggio}
            {parolaEl}
          </div>
        </div>
        {cont && !outro && <div style={{ position: "absolute", left: 0, top: -90, width: 1080, height: 300 }}><Contatore c={cont} f={f} t0={fb} /></div>}
        <div style={{ position: "absolute", top: 0, left: 0, height: 10, width: `${Math.min(1, t / fineVoce) * 100}%`, background: VIOLA }} />
        {t < 4 && <div style={{ position: "absolute", bottom: 20, left: 0, width: 1080, textAlign: "center", fontFamily: INTER, fontSize: 22, color: "rgba(36,27,47,0.75)" }}>simulazione · numeri arrotondati · voce AI · non è consulenza</div>}
        {outro && (
          <AbsoluteFill style={{ background: VIOLA, alignItems: "center", justifyContent: "center", flexDirection: "row", gap: 60, opacity: ease(f, fineVoce * FPS, fineVoce * FPS + 6) }}>
            <div style={{ width: 400, height: 720 }}><PersonaggioC posa={POSE.saluto} posaNome="saluto" espr="felice" saluto={f / 3} chiusi={blink} /></div>
            <div><div style={{ fontFamily: ANTON, fontSize: 130, color: "#fff" }}>I CONTI DI C</div><div style={{ fontFamily: MONO, fontSize: 44, color: "#fff" }}>@cthe.trader</div></div>
          </AbsoluteFill>
        )}
        <Audio src={staticFile(`${R.cartella}/mix.wav`)} />
      </AbsoluteFill>
    );
  }

  return (
    <AbsoluteFill style={{ background: "#f4ecdf", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${shX}px, ${shY}px) scale(${zoomCut})`, transformOrigin: `${cx}px ${Math.max(700, cy - H * 0.78)}px` }}>
        <Scena nome={B.scena} sfoca={sfondoSfocato} />
        {conGrafica && <AbsoluteFill style={{ background: "rgba(250,246,238,0.42)" }} />}
        {fondo}
        {personaggio}
      </AbsoluteFill>
      <AbsoluteFill style={{ transform: `translate(${shX * 0.5}px, ${Math.sin(f / 20) * 6 + shY * 0.5}px)` }}>{elementi}</AbsoluteFill>

      {/* HUD */}
      {cont && !outro && <Contatore c={cont} f={f} t0={fb} />}
      <div style={{ position: "absolute", top: 0, left: 0, height: 12, width: `${Math.min(1, t / fineVoce) * 100}%`, background: VIOLA }} />

      {/* parola gialla */}
      {parolaEl}

      {t < 3.5 && <div style={{ position: "absolute", top: 1860, left: 0, right: 0, textAlign: "center", fontFamily: INTER, fontSize: 24, color: "rgba(36,27,47,0.75)" }}>simulazione · numeri arrotondati · voce AI · non è consulenza</div>}

      {/* chiusura */}
      {outro && (
        <AbsoluteFill style={{ background: VIOLA, alignItems: "center", justifyContent: "center", opacity: ease(f, fineVoce * FPS, fineVoce * FPS + 6) }}>
          <div style={{ width: 520, height: 940 }}>
            <PersonaggioC posa={POSE.saluto} posaNome="saluto" espr="felice" saluto={f / 3} chiusi={blink} />
          </div>
          <div style={{ fontFamily: ANTON, fontSize: 110, color: "#fff", marginTop: 20 }}>I CONTI DI C</div>
          <div style={{ fontFamily: MONO, fontSize: 40, color: "#fff" }}>@cthe.trader</div>
        </AbsoluteFill>
      )}
      <Audio src={staticFile(`${R.cartella}/mix.wav`)} />
    </AbsoluteFill>
  );
};

// copertina: C grande con espressione, titolo in alto nella zona 4:5
export const CoverCC2: React.FC<{ id: string }> = ({ id }) => {
  const R: Reel = DATI_CC2[id];
  const c = R.cop;
  return (
    <AbsoluteFill style={{ background: "#f4ecdf" }}>
      <Scena nome={c.scena} sfoca={3} />
      <AbsoluteFill style={{ background: "rgba(244,236,223,0.25)" }} />
      {c.emoji && <div style={{ position: "absolute", left: 640, top: 900, fontSize: 300, transform: "rotate(10deg)", filter: "drop-shadow(0 10px 0 rgba(36,27,47,0.35))" }}>{c.emoji}</div>}
      <div style={{ position: "absolute", left: 60, top: 820, width: 640, height: 1152 }}>
        <PersonaggioC posa={POSE[c.posa as Posa]} posaNome={c.posa} espr={c.espr} />
      </div>
      <div style={{ position: "absolute", left: 50, right: 50, top: 370, textAlign: "center", fontFamily: ANTON, fontSize: 140, lineHeight: 1.02, color: LINEA, textTransform: "uppercase", textShadow: "0 8px 0 rgba(255,255,255,0.9)" }}>
        {(c.righe as string[]).map((r, i) => <div key={i}><Ev s={r} /></div>)}
      </div>
      <div style={{ position: "absolute", top: 296, left: 40, fontFamily: MONO, fontWeight: 700, fontSize: 34, color: "#fff", background: VIOLA, padding: "4px 14px", borderRadius: 10 }}>I CONTI DI C #{R.n}</div>
    </AbsoluteFill>
  );
};

// miniatura YouTube 1280×720 del video lungo: C grande a sinistra, titolo a destra
export const MiniaturaCC2: React.FC<{ id: string }> = ({ id }) => {
  const R: Reel = DATI_CC2[id];
  const c = R.cop;
  return (
    <AbsoluteFill style={{ background: "#f4ecdf", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: -40, top: -760, width: 1080, height: 1920, transform: "scale(1.25)", transformOrigin: "0 0" }}><Scena nome={c.scena} sfoca={4} /></div>
      <AbsoluteFill style={{ background: "rgba(244,236,223,0.3)" }} />
      <div style={{ position: "absolute", left: -10, top: 60, width: 560, height: 1008 }}>
        <PersonaggioC posa={POSE[c.posa as Posa]} posaNome={c.posa} espr={c.espr} />
      </div>
      {c.emoji && <div style={{ position: "absolute", left: 400, top: 430, fontSize: 200, transform: "rotate(10deg)", filter: "drop-shadow(0 10px 0 rgba(36,27,47,0.35))" }}>{c.emoji}</div>}
      <div style={{ position: "absolute", left: 560, right: 40, top: 150, fontFamily: ANTON, fontSize: 120, lineHeight: 1.02, color: LINEA, textTransform: "uppercase", textShadow: "0 8px 0 rgba(255,255,255,0.9)" }}>
        {(c.righe as string[]).map((r, i) => <div key={i}><Ev s={r} /></div>)}
      </div>
      <div style={{ position: "absolute", top: 50, left: 560, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: "#fff", background: VIOLA, padding: "4px 14px", borderRadius: 10 }}>I CONTI DI C</div>
    </AbsoluteFill>
  );
};
