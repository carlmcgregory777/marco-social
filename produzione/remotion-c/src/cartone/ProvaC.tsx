// Foglio di prova: tutte le pose e le espressioni di C cartone.
import React from "react";
import { AbsoluteFill } from "remotion";
import { PersonaggioC, POSE, Posa, Espr } from "./PersonaggioC";

const POSE_N = Object.keys(POSE) as Posa[];
const ESPR: Espr[] = ["normale", "felice", "shock", "arrabbiato", "dubbio", "triste", "furbo", "sicuro"];

export const ProvaC: React.FC = () => (
  <AbsoluteFill style={{ background: "#f4ecdf", flexDirection: "row", flexWrap: "wrap", padding: 20 }}>
    {POSE_N.map((p, i) => (
      <div key={p} style={{ width: 300, height: 600, position: "relative", margin: 10 }}>
        <div style={{ position: "absolute", inset: "40px 40px 20px 40px" }}>
          <PersonaggioC posa={POSE[p]} posaNome={p} espr={ESPR[i % ESPR.length]} />
        </div>
        <div style={{ position: "absolute", top: 0, width: "100%", textAlign: "center", font: "bold 26px Arial" }}>{p} · {ESPR[i % ESPR.length]}</div>
      </div>
    ))}
  </AbsoluteFill>
);
