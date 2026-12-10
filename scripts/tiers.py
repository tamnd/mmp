#!/usr/bin/env python3
"""Count the status of the rows of tiers T1 to T9 of spec 07, write records/tiers.json and the list of the rows of T1 to T6 that are left.

Milestone S5 (spec 15) asks that tiers T1 and T3 be at least 70 percent `proved`, `proved-mod` or `proved-ext`. Milestone S8 asks that tiers T1 to T6 be at least 90 percent `proved`, `proved-mod` or `proved-ext`, and that the rows of tiers T7 to T9 be `stated`. A row of spec 07 says in its column "What it gives" which Lean objects it gives. The table ROWS below lists them, with their Lean names in mmp-lean. Each name is a definition or a statement; a proved theorem of mmp-lean counts as a statement. A row whose column names no Lean object, or whose object has no Lean name yet, has an empty list. The table NOTES has remarks on a row that do not change its status, and the table NEXT says what a row that is left waits on.

The status of a name comes from the status files only, by the rules of spec 08.3 and of `mmp index`:
- A statement takes its status from formalization.yaml of mmp-lean: `proved` and `proved-mod` stay, `known` is `stated` (a published result, stated as a named Prop and not proved yet), `open` and `claimed` stay. A statement that is not in that file is `unstated`.
- A node of the map (`blueprint/nodes/`) may link a statement to its proof, as `lean: { statement: S, proof: P }` (spec 08.3). When formalization.yaml lists P as `proved` or `proved-mod`, the statement S takes the status of P.
- A definition is `defined` when formalization.yaml lists it, or when records/lean.json has it and it uses the three standard axioms only. Otherwise it is `unstated`.

The status of a row:
- A row whose column Use in spec 07 is `read` asks for no Lean statement. When it has no name and no missing object, its status is `read`, and it is counted apart from the other statuses.
- A row with no name, or with an object that has no Lean name yet (the table MISSING), is `unstated`.
- A row with an `unstated` name is `unstated`.
- A row with only definitions is `defined`.
- Otherwise the row has the weakest status of its statements, in the order `proved`, `proved-ext`, `proved-mod`, `stated`, `open`, `claimed`.

The counts are kept apart, one per status, as spec 12.2 and spec 14 ask. The script adds no two statuses together.

The list records/tiers.md has, for each tier of LEFT, the rows that are not `proved`, `proved-mod` or `proved-ext` and not to read, with their status and their next step. The next step follows from the status and the column Use, and NEXT adds the named hypotheses and the rows that a row waits on.

Commands:
  tiers.py write --lean FILE --commit SHA
      Read FILE, the formalization.yaml of mmp-lean at commit SHA, records/lean.json and the nodes of the map, and write records/tiers.json and records/tiers.md.
  tiers.py check
      Check that records/tiers.json has the rows of spec 07 for the tiers of TIERS, with their column Use, that its counts agree with its rows, and that records/tiers.md is the list that its rows give. It needs no Lean.

The script uses only the standard library.
"""

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = ROOT / "docs" / "spec" / "07-corpus.md"
LEAN = ROOT / "records" / "lean.json"
RECORD = ROOT / "records" / "tiers.json"
LIST = ROOT / "records" / "tiers.md"
NODES = ROOT / "blueprint" / "nodes"
TIERS = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9"]
LEFT = ["T1", "T2", "T3", "T4", "T5", "T6"]
DONE = {"proved", "proved-mod", "proved-ext"}
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
ORDER = ["proved", "proved-ext", "proved-mod", "defined", "stated", "open", "claimed", "unstated"]
STATEMENT = {"proved": "proved", "proved-mod": "proved-mod", "proved-ext": "proved-ext", "known": "stated", "open": "open", "claimed": "claimed"}

D, S = "definition", "statement"
M = "MinimalModel."
T = M + "Toric."
# The Lean names of the column "What it gives" of spec 07.2 to 07.10.
ROWS = {
    "T1-01": [(M + "IsVariety", D)],
    "T1-02": [(M + "NormalVariety", D), (M + "PrimeDivisor", D), (M + "ordAt", D)],
    "T1-03": [(M + "Divisor", D), (M + "RLinEquiv", D)],
    "T1-04": [(M + "IsQCartier", D), (M + "IsRCartier", D), (M + "IsQFactorial", D)],
    "T1-05": [(M + "CanonicalDivisor", D)],
    "T1-06": [(M + "Surface.IsCurveContraction.pullback", D)],
    "T1-07": [(M + "planeIntersectionData", D)],
    "T1-08": [(M + "IntersectionData.N₁", D), (M + "IntersectionData.finiteDim", D)],
    "T1-09": [(M + "IntersectionData.coneOfCurves", D)],
    "T1-10": [(M + "IsAmple", D), (M + "IsNef", D), (M + "KleimanCriterion", S)],
    "T1-11": [(M + "IsBig", D), (M + "IsPseudoEffective", D)],
    "T1-12": [(M + "iitakaDim", D), (M + "IitakaConj", S)],
    "T1-13": [(M + "numericalDim", D)],
    "T1-14": [(M + "divisorialSheaf", D), (M + "HigherDirectImagesVanish", D)],
    "T1-15": [(M + "IsContraction", D), (M + "IsFlip", D), (M + "HasLogResolution", D)],
    "T1-16": [(M + "HasLogResolution", D)],
    "T2-01": [],
    "T2-02": [(M + "KawamataViehweg", S)],
    "T2-03": [(M + "KollarTorsionFree", S)],
    "T2-04": [],
    "T2-05": [(M + "BasepointFree", S)],
    "T2-06": [(M + "RationalityTheorem", S)],
    "T2-07": [(M + "ConeTheoremKlt", S)],
    "T2-08": [(M + "ContractionTheorem", S)],
    "T2-09": [(M + "LengthOfExtremalRays", S)],
    "T2-10": [],
    "T2-11": [(M + "ConeTheoremLc", S)],
    "T2-12": [],
    "T2-13": [],
    "T3-01": [(M + "Surface.inter", D), (M + "SurfaceRiemannRoch", S), (M + "SurfaceIntersectionForm", S)],
    "T3-02": [(M + "HodgeIndexTheorem", S)],
    "T3-03": [(M + "Castelnuovo", S)],
    "T3-04": [(M + "SurfaceConeTheorem", S)],
    "T3-05": [(M + "SurfaceMMP", S)],
    "T3-06": [(M + "ZariskiDecomposition", S)],
    "T3-07": [(M + "ArtinContraction", S)],
    "T3-08": [(M + "LcSurfaceMMP", S)],
    "T3-09": [(M + "SurfaceAbundance", S)],
    "T3-10": [(M + "LcSurfaceProgram", S), (M + "AllCharSurfaceAbundance", S)],
    "T3-11": [(M + "LogSurfaceAbundance", S)],
    "T3-12": [(M + "AlexeevLiuSmallVolumes", S), (M + "AlexeevLiuAccumulation", S)],
    "T4-01": [(M + "LogDiscrepancyIs", D)],
    "T4-02": [
        (M + "IsTerminal", D), (M + "IsCanonical", D), (M + "IsKlt", D),
        (M + "IsPlt", D), (M + "IsDlt", D), (M + "IsLc", D),
    ],
    "T4-03": [],
    "T4-04": [],
    "T4-05": [],
    "T4-06": [],
    "T4-07": [(M + "mld", D), (M + "lct", D)],
    "T4-08": [],
    "T4-09": [],
    "T4-10": [],
    "T4-11": [],
    "T4-12": [],
    "T4-13": [],
    "T5-01": [
        (T + "IsRationalPolyhedral", D), (T + "IsStronglyConvex", D), (T + "IsFace", D),
        (T + "dualMonoid", D), (T + "IsRationalPolyhedral.fg_dualMonoid", S),
    ],
    "T5-02": [(T + "Fan", D), (T + "Fan.IsSimplicialFan", D), (T + "Fan.IsComplete", D), (T + "Fan.IsProjectiveFan", D)],
    "T5-03": [
        (T + "Fan.TDivisor", D), (T + "Fan.rayDivisor", D), (T + "Fan.intersectionData", D),
        (T + "Fan.exists_unique_wall_relation", S), (T + "Fan.exists_isPrincipal_sub_toDivisor", S),
    ],
    "T5-04": [(T + "ToricConeTheorem", S)],
    "T5-05": [(T + "Fan.contraction", D), (T + "Fan.flipped", D), (T + "ToricFlipExists", S)],
    "T5-06": [(T + "ToricTermination", S)],
    "T5-07": [(T + "Fan.logDiscrepancyIs_monomialValuation", S), (T + "Fan.mld_le_monomialValuation", S)],
    "T5-08": [],
    "T5-09": [],
    "T5-10": [(T + "Fan.toricVariety", D), (T + "Fan.toNormalVariety", D), (T + "Fan.chartFunctor", D)],
    "T5-11": [(M + "HanLiuEncACC", S)],
    "T5-12": [],
    "T6-01": [(M + "ThreefoldFlips", S)],
    "T6-02": [(M + "ThreefoldFlips", S)],
    "T6-03": [(M + "ThreefoldTermination", S)],
    "T6-04": [(M + "ThreefoldAbundance", S)],
    "T6-05": [(M + "ThreefoldLcMMP", S)],
    "T6-06": [],
    "T6-07": [],
    "T6-08": [],
    "T7-01": [(M + "HaconMcKernanFlips", S)],
    "T7-02": [
        (M + "KltFlips", S), (M + "BCHM", S), (M + "FiniteGenerationCanonical", S),
        (M + "FinitenessOfModels", S), (M + "MoriFibreSpaceOutput", S), (M + "FanoTypeMDS", S),
    ],
    "T7-03": [],
    "T7-04": [],
    "T7-05": [(M + "BirkarEffectiveFive", S), (M + "BirkarWeakNonVanishing", S)],
    "T7-06": [(M + "LcFlips", S)],
    "T7-07": [(M + "Sarkisov", S)],
    "T7-08": [(M + "StrongSarkisovLe4", S)],
    "T7-09": [(M + "FanoTypeMDS", S)],
    "T7-10": [],
    "T8-01": [(M + "ShokurovReduction", S)],
    "T8-02": [(M + "BirkarTermination", S)],
    "T8-03": [(M + "SpecialTermination", S)],
    "T8-04": [(M + "CanonicalFourfoldTermination", S)],
    "T8-05": [(M + "AHKTermination", S)],
    "T8-06": [(M + "TerminationPseffLc4", S)],
    "T8-07": [(M + "HanLiuReduction", S)],
    "T8-08": [(M + "GeneralTypeMldFinite", S), (M + "GeneralTypeBoundedFibres", S)],
    "T8-09": [(M + "TerminationBigLe5", S)],
    "T8-10": [],
    "T8-11": [],
    "T8-12": [(M + "GenPair", D), (M + "IsGenLc", D), (M + "HaconLiuFlips", S)],
    "T9-01": [(M + "AbundanceBig", S)],
    "T9-02": [(M + "numericalDim", D), (M + "AbundanceNuZero", S)],
    "T9-03": [(M + "AbundanceNuZero", S)],
    "T9-04": [(M + "DHPReduction", S)],
    "T9-05": [(M + "GeneralizedAbundance", S)],
    "T9-06": [(M + "LiuXuReduction", S)],
    "T9-07": [(M + "HashizumeReduction", S)],
    "T9-08": [],
    "T9-09": [],
    "T9-10": [],
}
# The objects of the column "What it gives" that have no Lean name yet.
MISSING = {
    "T1-11": "the volume vol has no Lean definition",
    "T2-01": "Kodaira vanishing has no Lean statement of its own; S02 KawamataViehweg (row T2-02) contains it as a special case",
    "T2-04": "the non-vanishing theorem of Shokurov has no Lean statement; NonVanishing is the non-vanishing conjecture, another statement",
    "T2-11": "the contraction and vanishing theorems for lc pairs of Fujino have no Lean statement; only the cone theorem S05 ConeTheoremLc is stated",
    "T2-13": "Nadel vanishing and multiplier ideals have no Lean definition or statement",
    "T4-03": "the test on one log resolution (KM98 2.32), isKlt_iff_of_logResolution, has no Lean statement",
    "T4-04": "cones over curves, quotient singularities and the Reid-Tai criterion have no Lean definition or statement; MinimalModel/Fidelity/Ajit.lean only computes the age of one cyclic quotient singularity",
    "T4-05": "Mori's classification of terminal 3-fold singularities and Reid's basket have no Lean object, and experiment E1 of spec 13 has no run",
    "T4-06": "inversion of adjunction (Kawakita) has no Lean statement",
    "T4-08": "the theorems of Ein, Mustata and Yasuda on smooth and lci varieties have no Lean statement; LSCMld (S50) is the general conjecture",
    "T4-09": "the ACC for mld of Kawakita on smooth 3-folds and on a fixed 3-fold has no Lean statement",
    "T4-10": "the ACC for 3-fold mld near 1 and the accumulation point 5/6 of Han, Liu and Luo have no Lean statement",
    "T4-11": "the counterexamples of Nakamura and Shibata (PIA, LSC in families, the index conjecture outside klt) have no Lean object",
    "T5-07": "Borisov's toric ACC for mld has no Lean statement, and the formula of the toric mld by the Newton polytope is only proved as an upper bound",
    "T5-08": "Ambro's lower semicontinuity of mld for toric varieties has no Lean statement",
    "T5-09": "the secondary fan has no Lean definition, and S37 FanoTypeMDS has no toric case",
    "T6-06": "the bound vol >= 1/1680 and the case chi = 1 of Chen and Chen have no Lean statement, and experiment E1 of spec 13 has no run",
    "T6-07": "the graded ring database of Brown, Kasprzyk and Reid is not in the repositories, and experiment E1 of spec 13 has no run",
    "T6-08": "the algorithm of Yasuda for the 3-fold MMP over computable fields has no Lean object",
}
# Remarks on a row that do not change its status.
NOTES = {
    "T5-03": "the class group is generated by the torus-invariant divisors (exists_isPrincipal_sub_toDivisor), and intersectionData gives N^1; Pic has no Lean definition of its own",
    "T5-04": "the combinatorial form; the geometric form needs the curves V(tau) of the toric variety as a scheme, as the node toric-cone-theorem says",
    "T6-01": "S15 ThreefoldFlips is the existence of 3-fold klt flips, which contains the terminal flips of Mori; these have no statement of their own",
    "T7-02": "the induction A_n to F_n of BCHM (Theorems A to F) is the steps of the proof of Theorem 1.2 and is not stated, as the docstring of MinimalModel.BCHM says",
}
# What a row of LEFT that is left waits on, after the next step that its status gives.
NEXT = {
    "T1-10": "KleimanCriterion is the named hypothesis H5 of S5, used by T3-04",
    "T1-12": "IitakaConj is S46; the definition iitakaDim builds",
    "T2-02": "AxiomMath/MMP has it for smooth varieties with an snc boundary",
    "T2-05": "the proof of KM98 uses the non-vanishing theorem (T2-04, not stated) and Kawamata-Viehweg vanishing (T2-02)",
    "T2-06": "the proof of KM98 uses T2-02 and T2-04",
    "T2-07": "AxiomMath/MMP has the relative cone theorem for klt pairs; the proof of KM98 uses T2-05 and T2-06",
    "T2-08": "the proof of KM98 uses T2-05 and T2-07",
    "T2-09": "the proof uses bend and break, which has no Lean statement",
    "T3-01": "SurfaceRiemannRoch and SurfaceIntersectionForm are the named hypotheses H2 and H3 of S5, used by T3-02 and T3-04",
    "T3-03": "the plan of S5 proves Surface.castelnuovo mod H1 RegularSurfacePoints, H2 SurfaceRiemannRoch, H3 SurfaceIntersectionForm, H4 FreeContraction and H5 KleimanCriterion",
    "T3-05": "the plan of S5 proves Surface.minimalModel mod H1 to H5, after T3-03 and T3-04",
    "T3-06": "the negative definite part uses T3-02",
    "T3-08": "the proof of Fujino uses T3-03 and T3-04",
    "T5-11": "HanLiuEncACC is S52, Target T of route R3; milestone S8 asks only for partial results on it",
    "T6-03": "AxiomMath/MMP has the 3-fold program",
    "T6-05": "AxiomMath/MMP has projectiveLowerLogMMP_three",
}
# The next step of a row that is left, by its status and its column Use.
STEP = {
    "defined": "none in Lean: the row gives definitions only, and they build",
    "open": "none planned: an open conjecture",
    "claimed": "check the claim (route R1)",
}


def spec_rows() -> dict[str, tuple[str, str]]:
    """Return the id, the column Work and the column Use of each row of the tiers of TIERS in spec 07."""
    rows = {}
    pattern = re.compile(r"^\| ((?:" + "|".join(TIERS) + r")-\d\d) \|")
    for line in SPEC.read_text(encoding="utf-8").split("\n"):
        if pattern.match(line):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            rows[cells[0]] = (cells[1], cells[4])
    return rows


def formalization(path: pathlib.Path) -> dict[str, tuple[str, str]]:
    """Return the kind and the status of each entry of main_results in a formalization.yaml."""
    entries, name, kind = {}, None, None
    for line in path.read_text(encoding="utf-8").split("\n"):
        if m := re.match(r"^    - name: (\S+)\s*$", line):
            name, kind = m.group(1), None
        elif (m := re.match(r"^      kind: (\S+)\s*$", line)) and name:
            kind = m.group(1)
        elif (m := re.match(r"^      status: (\S+)\s*$", line)) and name:
            entries[name] = (kind or "", m.group(1))
            name = None
    return entries


def proofs() -> dict[str, str]:
    """Return the proof of each statement that a node of the map links to one, from its key lean (spec 08.3)."""
    pattern = re.compile(r"^lean: \{ statement: (\S+), proof: (\S+) \}\s*$")
    out = {}
    for path in sorted(NODES.glob("*.yaml")):
        for line in path.read_text(encoding="utf-8").split("\n"):
            if m := pattern.match(line):
                out[m.group(1)] = m.group(2)
    return out


def status_of(name: str, role: str, fy: dict, decls: dict, proof: str | None = None) -> tuple[str, str]:
    """Return the status of a name and the file it comes from. A statement with a proof that is proved or proved-mod takes the status of the proof."""
    if role == S:
        if proof and proof != name and proof in fy and fy[proof][1] in ("proved", "proved-mod"):
            return fy[proof][1], "formalization.yaml, proof " + proof
        if name in fy and fy[name][1] in STATEMENT:
            return STATEMENT[fy[name][1]], "formalization.yaml"
        return "unstated", "none"
    if name in fy and fy[name][1] == "proved":
        return "defined", "formalization.yaml"
    if name in decls and set(decls[name]["axioms"]) <= STANDARD:
        return "defined", "records/lean.json"
    return "unstated", "none"


def row_status(items: list[dict], missing: bool, use: str = "") -> str:
    """Return the status of a row from the status of its names, from its missing objects and from its column Use."""
    if use == "read" and not items and not missing:
        return "read"
    if missing or not items or any(i["status"] == "unstated" for i in items):
        return "unstated"
    stmts = [i["status"] for i in items if i["role"] == S]
    if not stmts:
        return "defined"
    return max(stmts, key=ORDER.index)


def counts(rows: list[dict]) -> dict[str, int]:
    """Return the number of rows of each status, in the order of ORDER, and then the number of rows to read."""
    return {s: sum(r["status"] == s for r in rows) for s in ORDER + ["read"]}


def step(row: dict) -> str:
    """Return the next step of a row that is left, from its status, its column Use, its missing objects and NEXT."""
    st, use = row["status"], row["use"]
    if st == "unstated":
        text = "make the example or the computation (spec 13)" if use == "ex" else "state it"
        why = row.get("missing") or ", ".join(i["name"] for i in row["names"] if i["status"] == "unstated") + " not in formalization.yaml"
        text += ": " + why
    elif st == "stated":
        text = {
            "bridge": "bridge it to AxiomMath/MMP (proved-ext), or prove it",
            "state": "prove it; spec 07 plans only the statement, a named hypothesis until it is proved",
        }.get(use, "prove it")
    else:
        text = STEP.get(st, "")
    if row["id"] in NEXT:
        text += "; " + NEXT[row["id"]]
    return text


def render(out: dict) -> str:
    """Return the list of the rows of the tiers of LEFT that are left, from records/tiers.json."""
    fc, lc = out["formalization"]["commit"][:7], out["lean"]["commit"][:7]
    lines = [
        "# The rows of tiers T1 to T6 that are left",
        "",
        f"This list is written by `scripts/tiers.py write` from `records/tiers.json`, with formalization.yaml of mmp-lean at commit {fc} and `records/lean.json` at commit {lc}. Do not edit it by hand. Milestone S8 (spec 15) asks that tiers T1 to T6 be at least 90 percent `proved`, `proved-mod` or `proved-ext`. A row is left when its status is none of these three. A row whose column Use is `read` asks for no Lean statement; it is counted apart and not listed.",
        "",
        "A row of definitions only is `defined`. Spec 15 counts only `proved`, `proved-mod` and `proved-ext`, so these rows are listed, although they need no Lean proof. The next step is the step that the status and the column Use give: state it, prove it, bridge it, or make the example. After it come the named hypotheses and the rows that the row waits on.",
        "",
        "| Tier | Rows | Read | Done | Left | " + " | ".join(ORDER) + " |",
        "|---|---|---|---|---|" + "---|" * len(ORDER),
    ]
    for tier in LEFT:
        t = out["tiers"][tier]
        c = t["counts"]
        done = sum(c[s] for s in DONE)
        lines.append(f"| {tier} | {t['rows']} | {c['read']} | {done} of {t['rows'] - c['read']} | {t['rows'] - c['read'] - done} | " + " | ".join(str(c[s]) for s in ORDER) + " |")
    for tier in LEFT:
        t = out["tiers"][tier]
        left = [r for r in t["list"] if r["status"] not in DONE and r["status"] != "read"]
        lines += ["", f"## {tier}", ""]
        if left:
            lines += ["| Row | Work | Use | Status | Next step |", "|---|---|---|---|---|"]
            lines += [f"| {r['id']} | {r['work']} | {r['use']} | `{r['status']}` | {step(r)} |" for r in left]
        else:
            lines.append("No row is left.")
        read = [r["id"] for r in t["list"] if r["status"] == "read"]
        done = [f"{r['id']} (`{r['status']}`)" for r in t["list"] if r["status"] in DONE]
        lines += ["", "Done: " + (", ".join(done) or "none") + ". To read: " + (", ".join(read) or "none") + "."]
    return "\n".join(lines) + "\n"


def write(lean: pathlib.Path, commit: str) -> int:
    fy = formalization(lean)
    record = json.loads(LEAN.read_text(encoding="utf-8"))
    spec = spec_rows()
    proof = proofs()
    out = {
        "spec": "docs/spec/07-corpus.md, sections 7.2 to 7.10",
        "formalization": {"repository": "https://github.com/tamnd/mmp-lean", "commit": commit, "file": "formalization.yaml"},
        "lean": {"file": "records/lean.json", "commit": record["commit"]},
        "tiers": {},
    }
    for tier in TIERS:
        rows = []
        for rid in sorted(r for r in spec if r.startswith(tier + "-")):
            items = []
            for name, role in ROWS[rid]:
                st, src = status_of(name, role, fy, record["decls"], proof.get(name) if role == S else None)
                items.append({"name": name, "role": role, "status": st, "from": src})
            work, use = spec[rid]
            row = {"id": rid, "work": work, "use": use, "status": row_status(items, rid in MISSING, use), "names": items}
            if rid in MISSING:
                row["missing"] = MISSING[rid]
            if rid in NOTES:
                row["note"] = NOTES[rid]
            rows.append(row)
        out["tiers"][tier] = {"rows": len(rows), "counts": counts(rows), "list": rows}
    RECORD.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    LIST.write_text(render(out), encoding="utf-8")
    for tier in TIERS:
        t = out["tiers"][tier]
        print(tier, t["rows"], "rows:", ", ".join(f"{n} {s}" for s, n in t["counts"].items() if n))
    return 0


def check() -> int:
    faults = []
    out = json.loads(RECORD.read_text(encoding="utf-8"))
    spec = spec_rows()
    for tier in TIERS:
        t = out["tiers"][tier]
        ids = [r["id"] for r in t["list"]]
        want = sorted(r for r in spec if r.startswith(tier + "-"))
        if ids != want:
            faults.append(f"{tier}: the rows {ids} are not the rows {want} of spec 07")
        if sorted(ROWS) != sorted(spec):
            faults.append("the table ROWS does not have the rows of spec 07")
        if t["rows"] != len(t["list"]) or t["counts"] != counts(t["list"]):
            faults.append(f"{tier}: the counts do not agree with the rows")
        for r in t["list"]:
            if r["status"] != row_status(r["names"], "missing" in r, r.get("use", "")):
                faults.append(f"{r['id']}: the status {r['status']} does not follow from its names")
            if r["id"] in spec and r.get("use") != spec[r["id"]][1]:
                faults.append(f"{r['id']}: the column Use is not {spec[r['id']][1]} as in spec 07")
            if r.get("use") == "read" and r["names"]:
                faults.append(f"{r['id']}: a row to read has a Lean name")
    for rid in NEXT:
        if rid not in ROWS or rid[:2] not in LEFT:
            faults.append(f"{rid}: the table NEXT has a row that is not a row of the tiers of LEFT")
    if not LIST.exists() or LIST.read_text(encoding="utf-8") != render(out):
        faults.append(f"{LIST.relative_to(ROOT)} is not the list that records/tiers.json gives; run tiers.py write")
    for f in faults:
        print(f)
    return 1 if faults else 0


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write")
    w.add_argument("--lean", required=True, type=pathlib.Path)
    w.add_argument("--commit", required=True)
    sub.add_parser("check")
    a = p.parse_args(argv)
    return write(a.lean, a.commit) if a.cmd == "write" else check()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
