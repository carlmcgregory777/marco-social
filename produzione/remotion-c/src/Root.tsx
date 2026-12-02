import { Composition } from "remotion";
import { ProvaC } from "./cartone/ProvaC";
import { ContiC2, CoverCC2, MiniaturaCC2, durataCC2 } from "./cartone/ContiC2";
import { DATI_CC2 } from "./cartone/cc2-dati";
import { ContiC, CoverContiC, durataContiC } from "./ContiC";
import { DATI_CONTIC } from "./contic-dati";
import { R8 } from "./R8";
import { R9 } from "./R9";
import { ALGORY1 } from "./ALGORY1";
import { ALGORY1C, CoverAlgory1 } from "./ALGORY1C";
import { ALGORY1V5, CoverAlgory1V5, CoverAlgory1V5Impatto } from "./ALGORY1V5";
import { A1POLONIA, A1PoloniaGrafiche, CoverA1Polonia } from "./A1POLONIA";
import { A2ROMA, CoverA2Roma, DURATA_A2 } from "./A2ROMA";
import { A4MIDTERM, CoverA4, DURATA_A4 } from "./A4MIDTERM";
import { A5MILANO, CoverA5, DURATA_A5 } from "./A5MILANO";
import { A7SABELLA, CoverA7SABELLA, DURATA_A7 } from "./A7SABELLA";
import { A6ORACLE, CoverA6ORACLE, DURATA_A6 } from "./A6ORACLE";
import { A8MERCATO, CoverA8MERCATO, DURATA_A8 } from "./A8MERCATO";
import { A9MACHINE, CoverA9MACHINE, DURATA_A9 } from "./A9MACHINE";
import { A10PROP, CoverA10PROP, DURATA_A10 } from "./A10PROP";
import { A13QI, CoverA13QI, DURATA_A13QI } from "./A13QI";
import { A15BOLLETTE, CoverA15BOLLETTE, DURATA_A15BOLLETTE } from "./A15BOLLETTE";
import { A16BOMBA, CoverA16BOMBA, DURATA_A16BOMBA } from "./A16BOMBA";
import { A17LIBRO, CoverA17LIBRO, DURATA_A17LIBRO } from "./A17LIBRO";
import { A18CONTI, CoverA18CONTI, DURATA_A18CONTI } from "./A18CONTI";
import { A19EURO, CoverA19EURO, DURATA_A19EURO } from "./A19EURO";
import { A20GAS, CoverA20GAS, DURATA_A20GAS } from "./A20GAS";
import { A21TRUFFE, CoverA21TRUFFE, DURATA_A21TRUFFE } from "./A21TRUFFE";
import { A22BONUS, CoverA22BONUS, DURATA_A22BONUS } from "./A22BONUS";
import { A23AUMENTO, CoverA23AUMENTO, DURATA_A23AUMENTO } from "./A23AUMENTO";
import { A24TREDICESIMA, CoverA24TREDICESIMA, DURATA_A24TREDICESIMA } from "./A24TREDICESIMA";
import { A25PENSIONE, CoverA25PENSIONE, DURATA_A25PENSIONE } from "./A25PENSIONE";
import { A26PIENO, CoverA26PIENO, DURATA_A26PIENO } from "./A26PIENO";
import { A28NEONATI, CoverA28NEONATI, DURATA_A28NEONATI } from "./A28NEONATI";
import { BF1BLACK, CoverBF1BLACK, DURATA_BF1BLACK } from "./BF1BLACK";
import { BF2BLACK, DURATA_BF2BLACK } from "./BF2BLACK";
import { BF3BLACK, CoverBF3BLACK, DURATA_BF3BLACK } from "./BF3BLACK";
import { A27IRPEF, CoverA27IRPEF, DURATA_A27IRPEF } from "./A27IRPEF";
import { AL9INCUB, CoverAL9INCUB, DURATA_AL9INCUB } from "./AL9INCUB";
import { AL9H, DURATA_AL9H } from "./AL9H";
import { A14TAGLIO, CoverA14TAGLIO, DURATA_A14TAGLIO } from "./A14TAGLIO";
import { A12ARMI, CoverA12ARMI, DURATA_A12ARMI } from "./A12ARMI";
import { A11PENS, CoverA11PENS, DURATA_A11PENS } from "./A11PENS";
import { ALGORY11, CoverA11, DURATA_A11 } from "./ALGORY11";
import { HFAFF, DURATA_HF, CoverHF, CoverHF2 } from "./HFAFF";
import { HF3, CoverHF3, DURATA_HF3 } from "./HF3";
import { SHORTSC, CoverSHORTSC, DURATA_SHORTSC } from "./SHORTSC";
import { L0, DURATA_L0 } from "./L0";
import { P1HORMOZI, DURATA_P1HORMOZI } from "./P1HORMOZI";
import { P1REEL, DURATA_P1REEL } from "./P1REEL";
import { P1VERT, DURATA_P1VERT } from "./P1VERT";
import { P2TRAILER, DURATA_P2TRAILER } from "./P2TRAILER";
import { P2TRAILER2, DURATA_P2TRAILER2 } from "./P2TRAILER2";
import { P2FILM, DURATA_P2FILM } from "./P2FILM";
import { P2T2, DURATA_P2T2 } from "./P2T2";
import { P2V3, DURATA_P2V3 } from "./P2V3";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {Object.keys(DATI_CC2).map((id) => <Composition key={`cc2${id}`} id={`CC2-${id}`} component={ContiC2} durationInFrames={durataCC2(id)} fps={30} width={1080} height={1920} defaultProps={{ id }} />)}
      {Object.keys(DATI_CC2).map((id) => <Composition key={`cc2c${id}`} id={`CC2COVER-${id}`} component={CoverCC2} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ id }} />)}
      {Object.keys(DATI_CC2).map((id) => <Composition key={`cc2w${id}`} id={`CC2W-${id}`} component={ContiC2} durationInFrames={durataCC2(id)} fps={30} width={1920} height={1080} defaultProps={{ id, largo: true }} />)}
      {Object.keys(DATI_CC2).map((id) => <Composition key={`cc2m${id}`} id={`CC2THUMB-${id}`} component={MiniaturaCC2} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={{ id }} />)}
      <Composition id="PROVAC" component={ProvaC} durationInFrames={1} fps={30} width={2560} height={1300} />
      {Object.keys(DATI_CONTIC).map((id) => (
        <Composition key={id} id={`CONTIC-${id}`} component={ContiC} durationInFrames={durataContiC(id)} fps={30} width={1080} height={1920} defaultProps={{ id }} />
      ))}
      {Object.keys(DATI_CONTIC).map((id) => (
        <Composition key={`c${id}`} id={`CONTICCOVER-${id}`} component={CoverContiC} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ id }} />
      ))}
      <Composition id="L0" component={L0} durationInFrames={DURATA_L0} fps={30} width={1920} height={1080} />
      <Composition id="P1HORMOZI" component={P1HORMOZI} durationInFrames={DURATA_P1HORMOZI} fps={30} width={1920} height={1080} />
      <Composition id="P1REEL" component={P1REEL} durationInFrames={DURATA_P1REEL} fps={30} width={1080} height={1920} />
      <Composition id="P1VERT" component={P1VERT} durationInFrames={DURATA_P1VERT} fps={30} width={1080} height={1920} />
      <Composition id="P2TRAILER" component={P2TRAILER} durationInFrames={DURATA_P2TRAILER} fps={30} width={1920} height={1080} />
      <Composition id="P2TRAILER2" component={P2TRAILER2} durationInFrames={DURATA_P2TRAILER2} fps={30} width={1920} height={1080} />
      <Composition id="P2FILM" component={P2FILM} durationInFrames={DURATA_P2FILM} fps={30} width={1920} height={1080} />
      <Composition id="P2T2" component={P2T2} durationInFrames={DURATA_P2T2} fps={30} width={1920} height={1080} />
      <Composition id="P2V3" component={P2V3} durationInFrames={DURATA_P2V3} fps={30} width={1920} height={1080} />
      <Composition id="A4MIDTERM" component={A4MIDTERM} durationInFrames={DURATA_A4} fps={30} width={1080} height={1920} />
      <Composition id="A5MILANO" component={A5MILANO} durationInFrames={DURATA_A5} fps={30} width={1080} height={1920} />
      <Composition id="CoverA5" component={CoverA5} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A7SABELLA" component={A7SABELLA} durationInFrames={DURATA_A7} fps={30} width={1080} height={1920} />
      <Composition id="CoverA7SABELLA" component={CoverA7SABELLA} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A6ORACLE" component={A6ORACLE} durationInFrames={DURATA_A6} fps={30} width={1080} height={1920} />
      <Composition id="CoverA6ORACLE" component={CoverA6ORACLE} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A8MERCATO" component={A8MERCATO} durationInFrames={DURATA_A8} fps={30} width={1080} height={1920} />
      <Composition id="CoverA8MERCATO" component={CoverA8MERCATO} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A9MACHINE" component={A9MACHINE} durationInFrames={DURATA_A9} fps={30} width={1080} height={1920} />
      <Composition id="CoverA9MACHINE" component={CoverA9MACHINE} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A10PROP" component={A10PROP} durationInFrames={DURATA_A10} fps={30} width={1080} height={1920} />
      <Composition id="CoverA10PROP" component={CoverA10PROP} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A13QI" component={A13QI} durationInFrames={DURATA_A13QI} fps={30} width={1080} height={1920} />
      <Composition id="A14TAGLIO" component={A14TAGLIO} durationInFrames={DURATA_A14TAGLIO} fps={30} width={1080} height={1920} />
      <Composition id="CoverA14TAGLIO" component={CoverA14TAGLIO} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A15BOLLETTE" component={A15BOLLETTE} durationInFrames={DURATA_A15BOLLETTE} fps={30} width={1080} height={1920} />
      <Composition id="CoverA15BOLLETTE" component={CoverA15BOLLETTE} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A16BOMBA" component={A16BOMBA} durationInFrames={DURATA_A16BOMBA} fps={30} width={1080} height={1920} />
      <Composition id="CoverA16BOMBA" component={CoverA16BOMBA} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A17LIBRO" component={A17LIBRO} durationInFrames={DURATA_A17LIBRO} fps={30} width={1080} height={1920} />
      <Composition id="CoverA17LIBRO" component={CoverA17LIBRO} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A18CONTI" component={A18CONTI} durationInFrames={DURATA_A18CONTI} fps={30} width={1080} height={1920} />
      <Composition id="CoverA18CONTI" component={CoverA18CONTI} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A19EURO" component={A19EURO} durationInFrames={DURATA_A19EURO} fps={30} width={1080} height={1920} />
      <Composition id="CoverA19EURO" component={CoverA19EURO} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A20GAS" component={A20GAS} durationInFrames={DURATA_A20GAS} fps={30} width={1080} height={1920} />
      <Composition id="CoverA20GAS" component={CoverA20GAS} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A21TRUFFE" component={A21TRUFFE} durationInFrames={DURATA_A21TRUFFE} fps={30} width={1080} height={1920} />
      <Composition id="CoverA21TRUFFE" component={CoverA21TRUFFE} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A22BONUS" component={A22BONUS} durationInFrames={DURATA_A22BONUS} fps={30} width={1080} height={1920} />
      <Composition id="CoverA22BONUS" component={CoverA22BONUS} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="AL9INCUB" component={AL9INCUB} durationInFrames={DURATA_AL9INCUB} fps={30} width={1080} height={1920} />
      <Composition id="CoverAL9INCUB" component={CoverAL9INCUB} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="AL9H" component={AL9H} durationInFrames={DURATA_AL9H} fps={30} width={1080} height={1920} />
      <Composition id="CoverA13QI" component={CoverA13QI} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A12ARMI" component={A12ARMI} durationInFrames={DURATA_A12ARMI} fps={30} width={1080} height={1920} />
      <Composition id="CoverA12ARMI" component={CoverA12ARMI} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A11PENS" component={A11PENS} durationInFrames={DURATA_A11PENS} fps={30} width={1080} height={1920} />
      <Composition id="CoverA11PENS" component={CoverA11PENS} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="ALGORY11" component={ALGORY11} durationInFrames={DURATA_A11} fps={30} width={1080} height={1920} />
      <Composition id="CoverA11" component={CoverA11} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="CoverA4" component={CoverA4} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="SHORTSC" component={SHORTSC} durationInFrames={DURATA_SHORTSC} fps={30} width={1080} height={1920} />
      <Composition id="CoverSHORTSC" component={CoverSHORTSC} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="HF3" component={HF3} durationInFrames={DURATA_HF3} fps={30} width={1080} height={1920} />
      <Composition id="CoverHF3" component={CoverHF3} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="CoverHF2" component={CoverHF2} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="CoverHF" component={CoverHF} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="HFAFF" component={HFAFF} durationInFrames={DURATA_HF} fps={30} width={1080} height={1920} />
      <Composition id="R8" component={R8} durationInFrames={990} fps={30} width={1080} height={1920} />
      <Composition id="R9" component={R9} durationInFrames={1843} fps={30} width={1080} height={1920} />
      <Composition id="ALGORY1" component={ALGORY1} durationInFrames={1290} fps={30} width={1080} height={1920} />
      <Composition id="ALGORY1C" component={ALGORY1C} durationInFrames={1283} fps={30} width={1080} height={1920} />
      <Composition id="ALGORY1V5" component={ALGORY1V5} durationInFrames={1337} fps={30} width={1080} height={1920} />
      <Composition id="A1POLONIA" component={A1POLONIA} durationInFrames={1371} fps={30} width={1080} height={1920} />
      <Composition id="A2ROMA" component={A2ROMA} durationInFrames={DURATA_A2} fps={30} width={1080} height={1920} />
      <Composition id="CoverA2Roma" component={CoverA2Roma} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A23AUMENTO" component={A23AUMENTO} durationInFrames={DURATA_A23AUMENTO} fps={30} width={1080} height={1920} />
      <Composition id="CoverA23AUMENTO" component={CoverA23AUMENTO} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A24TREDICESIMA" component={A24TREDICESIMA} durationInFrames={DURATA_A24TREDICESIMA} fps={30} width={1080} height={1920} />
      <Composition id="CoverA24TREDICESIMA" component={CoverA24TREDICESIMA} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A25PENSIONE" component={A25PENSIONE} durationInFrames={DURATA_A25PENSIONE} fps={30} width={1080} height={1920} />
      <Composition id="CoverA25PENSIONE" component={CoverA25PENSIONE} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A26PIENO" component={A26PIENO} durationInFrames={DURATA_A26PIENO} fps={30} width={1080} height={1920} />
      <Composition id="CoverA26PIENO" component={CoverA26PIENO} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A28NEONATI" component={A28NEONATI} durationInFrames={DURATA_A28NEONATI} fps={30} width={1080} height={1920} />
      <Composition id="CoverA28NEONATI" component={CoverA28NEONATI} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="BF1BLACK" component={BF1BLACK} durationInFrames={DURATA_BF1BLACK} fps={30} width={1080} height={1920} />
      <Composition id="CoverBF1BLACK" component={CoverBF1BLACK} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="BF2BLACK" component={BF2BLACK} durationInFrames={DURATA_BF2BLACK} fps={30} width={1080} height={1920} />
      <Composition id="BF3BLACK" component={BF3BLACK} durationInFrames={DURATA_BF3BLACK} fps={30} width={1080} height={1920} />
      <Composition id="CoverBF3BLACK" component={CoverBF3BLACK} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A27IRPEF" component={A27IRPEF} durationInFrames={DURATA_A27IRPEF} fps={30} width={1080} height={1920} />
      <Composition id="CoverA27IRPEF" component={CoverA27IRPEF} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="CoverA1Polonia" component={CoverA1Polonia} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="A1PoloniaGrafiche" component={A1PoloniaGrafiche} durationInFrames={1535} fps={30} width={1080} height={1920} />
      <Composition id="CoverAlgory1V5" component={CoverAlgory1V5} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="CoverAlgory1V5Impatto" component={CoverAlgory1V5Impatto} durationInFrames={1} fps={30} width={1080} height={1920} />
      <Composition id="CoverAlgory1" component={CoverAlgory1} durationInFrames={1} fps={30} width={1080} height={1920} />
    </>
  );
};
