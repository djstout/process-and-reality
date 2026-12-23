"""Turn proofreading/abstracts-draft.md into proofreading/abstracts.md: the fixes below were each checked on the scan.

abstracts.md is then the source for the Abstracts (one entry to a line, *italic* marked by hand on the scan).
Run once; after that abstracts.md is edited by hand.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXES = [
    # ⟦vote | Vision⟧ spans: the right reading, checked on the scan
    ("⟦Conjunction and Disjunction; Creativity, the Principle of Novelty, Creative Advance; Togetherness, Concrescence; | Nonylny Ceative Adration ogetierry, she Prinesple e⟧",
     "Conjunction and Disjunction; Creativity, the Principle of Novelty, Creative Advance; Togetherness, Concrescence;"),
    ("⟦Creativity and Its | CreativityandIts⟧", "Creativity and Its"),
    ("-I. Order", "I. Order"),
    ("Causa ⟦Sut.. | - II.⟧ ‘Society’", "*Causa Sui.*\nII. ‘Society’"),
    ("Social Hierarchy..", "Social Hierarchy."),
    ("Protons. - V. Enduring", "Protons.\nV. Enduring"),
    ("⟦Life in | Lifein⟧", "Life in"),
    ("Causal ⟦Efficacy.. | Eficacy. VII.⟧ Causal Efficacy, Viscera", "Causal Efficacy.\nVII. Causal Efficacy, Viscera"),
    ("⟦of Philosophy | ofPhilosophy⟧", "of Philosophy"),
    ("⟦the Physical | thePhysical⟧", "the Physical"),
    ("Genetic Consideration ⟦is Analysis of | li tr, lyir pf togical trecenc⟧ the ⟦Concrescence, The Actual Entity Forma- liter; Morphological Analysis is Analysis of the Actual | Alyual oi tly Pacta-⟧ Entity as Concrete, Spatialized, ⟦Objective. | Objectivè. II.⟧ Finite Truth",
     "Genetic Consideration is Analysis of the Concrescence, The Actual Entity *Formaliter;* Morphological Analysis is Analysis of the Actual Entity as Concrete, Spatialized, *Objectivè.*\nII. Finite Truth"),
    ("Application (Continued). ⟦Nexus.. | IX Nexüs. X.⟧ Subjective Forms", "Application (Continued).\nIX. Nexūs.\nX. Subjective Forms"),
    ("one Role, no", "one Rôle, no"),
    ("I. ⟦fe If 188⟧ Simple", "I. Simple"),
    ("I. ⟦1a FE RL. Ey.⟧ Genetic", "I. Genetic"),
    ("Mathematical Forms, Sensa.. Elimination", "Mathematical Forms, Sensa.\nVII. Elimination"),
    ("⟦i. e. | ie.⟧ Postulates, ⟦i. e. | i.e.⟧ Axioms", "i.e. Postulates, i.e. Axioms"),
    ("\nCOORDINATE DIVISION\n", "\n"),  # Vision read the running head of p. 433 out of order
    ("Phiases", "Phases"),
    ("Two-Way Rdle,", "Two-Way Rôle,"),
    ("Physical Feeling; Role of Impartial", "Physical Feeling; Rôle of Impartial"),
    ("Re-en-action, Conformal", "Re-enaction, Conformal"),
    ("Responsive Re-enac-tion;", "Responsive Re-enaction;"),
    ("Tales That Might be Told of", "Tales That *Might* be *Told* of"),
    ("Hume’s Dialogues On Natural Religion;", "Hume’s *Dialogues On Natural Religion;*"),
    ("Sampling. Finite Numbers.", "Sampling, Finite Numbers."),
    # misprints, corrected (listed in the note on the text)
    ("Limits of Theory, Giveness,", "Limits of Theory, Givenness,"),
    ("Depth; Trivialty, Vagueness", "Depth; Triviality, Vagueness"),
    ("Contrast; Trivialty, Excess", "Contrast; Triviality, Excess"),
    ("External Environment, Amplifyer.", "External Environment, Amplifier."),
    ("Language, Its Functon;", "Language, Its Function;"),
    ("⟦Propositional Feelings | PropositionalFeelings⟧", "Propositional Feelings"),
    ("⟦Instrument Presupposes | InstrumentPresupposes⟧", "Instrument Presupposes"),
    ("\n1. Fluency", "\nI. Fluency"),
    ("Pseudo Sub-organisms, Pseudo Super-organisms", "*Pseudo* Sub-organisms, *Pseudo* Super-organisms"),
    ("the Timaeus, the Scholium, Milton", "the *Timaeus,* the *Scholium,* Milton"),
    ("III. Newton’s Scholium.", "III. Newton’s *Scholium.*"),
    ("IV. Newton’s Scholium,", "IV. Newton’s *Scholium,*"),
    ("Final Cause, Causa Sui.", "Final Cause, *Causa Sui.*"),
    ("Doctrine, Realitas Objectiva, Inspectio, Intuitio, Judicium;", "Doctrine, *Realitas Objectiva, Inspectio, Intuitio, Judicium;*"),
    ("Descartes’ Inspectio, Realitas Objectiva, ⟦Judicium. | Judгcium. III.⟧ Modern", "Descartes’ *Inspectio, Realitas Objectiva, Judicium.*\nIII. Modern"),
    ("Abandons Descartes’ Realitas Objectiva;", "Abandons Descartes’ *Realitas Objectiva;*"),
    ("Coincidence is Test of Congruence, not Meaning;", "Coincidence is *Test* of Congruence, not *Meaning;*"),
]


def main():
    s = (ROOT / "proofreading" / "abstracts-draft.md").read_text(encoding="utf-8")
    for old, new in FIXES:
        n = s.count(old)
        if n != 1:
            raise SystemExit(f"{n}× {old[:60]!r}")
        s = s.replace(old, new)
    s = re.sub(r"(\w)\.\.(?=\s|$)", r"\1.", s)                # entry's period + numeral read as a dot
    s = re.sub(r"(?m)(\w),$", r"\1.", s)                        # last entry on a page: its period read as a comma
    s = re.sub(r"^ABSTRACT ⟦\d+⟧\n", "", s, flags=re.M)          # running heads
    s = re.sub(r"(?m)^\d+$\n?", "", s)                          # stray page numbers
    # an entry carried over a page: join it to the entry it continues
    s = re.sub(r"\n\n---\n\n<!-- Page \d+ -->\n\n(?:SECTION\n)?(?=[IVXL]+\. |## |ABSTRACT)", "\n", s)
    s = re.sub(r"\n\n---\n\n<!-- Page \d+ -->\n\n(?:SECTION\n)?", " ", s)
    s = re.sub(r"\n\n---\n*$", "\n", s)
    s = re.sub(r"(?m)^(?:SECTION|<!-- Page \d+ -->)\n+", "", s)    # the column label; the numerals say it
    (ROOT / "proofreading" / "abstracts.md").write_text(s, encoding="utf-8")
    print("left to check:", s.count("⟦"))


if __name__ == "__main__":
    main()
