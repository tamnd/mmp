#!/usr/bin/env python3
"""Count the status of the rows of tiers T1, T3, T7, T8 and T9 of spec 07 and write records/tiers.json.

Milestone S5 (spec 15) asks that tiers T1 and T3 be at least 70 percent `proved`, `proved-mod` or `proved-ext`. Milestone S8 asks that the rows of tiers T7 to T9 be `stated`. A row of spec 07 says in its column "What it gives" which Lean objects it gives. The table ROWS below lists them, with their Lean names in mmp-lean. Each name is a definition or a statement. A row whose column names no Lean object, or whose object has no Lean name yet, has an empty list. The table NOTES has remarks on a row that do not change its status.

The status of a name comes from the status files only, by the rules of spec 08.3 and of `mmp index`:
- A statement takes its status from formalization.yaml of mmp-lean: `proved` and `proved-mod` stay, `known` is `stated` (a published result, stated as a named Prop and not proved yet), `open` and `claimed` stay. A statement that is not in that file is `unstated`.
- A definition is `defined` when formalization.yaml lists it, or when records/lean.json has it and it uses the three standard axioms only. Otherwise it is `unstated`.

The status of a row:
- A row whose column Use in spec 07 is `read` asks for no Lean statement. When it has no name and no missing object, its status is `read`, and it is counted apart from the other statuses.
- A row with no name, or with an object that has no Lean name yet (the table MISSING), is `unstated`.
- A row with an `unstated` name is `unstated`.
- A row with only definitions is `defined`.
- Otherwise the row has the weakest status of its statements, in the order `proved`, `proved-ext`, `proved-mod`, `stated`, `open`, `claimed`.

The counts are kept apart, one per status, as spec 12.2 and spec 14 ask. The script adds no two statuses together.

Commands:
  tiers.py write --lean FILE --commit SHA
      Read FILE, the formalization.yaml of mmp-lean at commit SHA, and records/lean.json, and write records/tiers.json.
  tiers.py check
      Check that records/tiers.json has the rows of spec 07 for the tiers of TIERS, with their column Use, and that its counts agree with its rows. It needs no Lean.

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
TIERS = ["T1", "T3", "T7", "T8", "T9"]
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
ORDER = ["proved", "proved-ext", "proved-mod", "defined", "stated", "open", "claimed", "unstated"]
STATEMENT = {"proved": "proved", "proved-mod": "proved-mod", "proved-ext": "proved-ext", "known": "stated", "open": "open", "claimed": "claimed"}

D, S = "definition", "statement"
M = "MinimalModel."
# The Lean names of the column "What it gives" of spec 07.2, 07.4, 07.8, 07.9 and 07.10.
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
    "T3-01": [(M + "Surface.inter", D), (M + "SurfaceRiemannRoch", S), (M + "SurfaceIntersectionForm", S)],
    "T3-02": [(M + "HodgeIndexTheorem", S)],
    "T3-03": [(M + "Castelnuovo", S)],
    "T3-04": [(M + "SurfaceConeTheorem", S)],
    "T3-05": [(M + "SurfaceMMP", S)],
    "T3-06": [],
    "T3-07": [],
    "T3-08": [(M + "LcSurfaceMMP", S)],
    "T3-09": [(M + "SurfaceAbundance", S)],
    "T3-10": [],
    "T3-11": [],
    "T3-12": [],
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
    "T9-04": [],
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
    "T3-06": "Zariski decomposition has no Lean statement",
    "T3-07": "Artin's contractibility criterion has no Lean statement",
    "T3-10": "S12 and S13 are stated in characteristic 0 only",
    "T3-11": "abundance for log surfaces without Q-factoriality or lc has no Lean statement",
    "T3-12": "the volumes of lc surfaces have no Lean statement",
    "T9-04": "the hypotheses of Demailly, Hacon and Paun, Theorem 1.4, need non-vanishing for semi-log canonical pairs and the restriction of sections to the reduced boundary of a dlt pair, and neither has a Lean definition",
}
# Remarks on a row that do not change its status.
NOTES = {
    "T7-02": "the induction A_n to F_n of BCHM (Theorems A to F) is the steps of the proof of Theorem 1.2 and is not stated, as the docstring of MinimalModel.BCHM says",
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


def status_of(name: str, role: str, fy: dict, decls: dict) -> tuple[str, str]:
    """Return the status of a name and the file it comes from."""
    if role == S:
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


def write(lean: pathlib.Path, commit: str) -> int:
    fy = formalization(lean)
    record = json.loads(LEAN.read_text(encoding="utf-8"))
    spec = spec_rows()
    out = {
        "spec": "docs/spec/07-corpus.md, sections 7.2, 7.4, 7.8, 7.9 and 7.10",
        "formalization": {"repository": "https://github.com/tamnd/mmp-lean", "commit": commit, "file": "formalization.yaml"},
        "lean": {"file": "records/lean.json", "commit": record["commit"]},
        "tiers": {},
    }
    for tier in TIERS:
        rows = []
        for rid in sorted(r for r in spec if r.startswith(tier + "-")):
            items = []
            for name, role in ROWS[rid]:
                st, src = status_of(name, role, fy, record["decls"])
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
