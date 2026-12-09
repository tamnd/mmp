# A3: the build of AxiomMath/MMP in more than one kernel

Step A3 of spec 04.3 replays the build of step A1 in `lean4checker`, and then checks it with lean4lean and nanoda as a second and a third kernel (spec 14.1, check Q3). Its exit is the replay logs, in the directory `A3/` next to this file.

The state of the step in `records/audit.json` is `in progress`. The workflow is written, and it has not run, because it needs the full build of step A1, and the chain of the workflow `audit-build` has not finished that build yet.

## The tools

All three checkers are those of the toolchain of AxiomMath/MMP, `leanprover/lean4:v4.35.0`, except nanoda.

| Checker | What it is | Where it comes from |
|---|---|---|
| `leanchecker` | lean4checker, part of the toolchain since Lean v4.28.0. It adds each constant again with the Lean kernel. | the toolchain v4.35.0 |
| `leanexport` | the exporter of lean4export, part of the toolchain since v4.35.0. It writes constants in the NDJSON format. | the toolchain v4.35.0 |
| `lean4lean` | a type checker for Lean written in Lean. It follows the C++ kernel, so it is a second implementation of the same design. | the toolchain v4.35.0, as `lean4lean --import` |
| `nanoda_bin` | a type checker for Lean written in Rust, an independent implementation | built from ammkrn/nanoda_lib at `0da9f98feadd3a0a2ef4b3dbcf52a298a6fef929`, the commit of the workflow `trust` of tamnd/mmp-lean; the toolchain bundles the older commit `3a2407216ee84a75f9e1aead6803d0578be06ae7` |

The `lean4lean` of the toolchain cannot read the `.olean` files of v4.35.0 directly: on a test package it stops with `incompatible header`. So lean4lean and nanoda check an export, as `lake comparator --paranoid` does, and only `leanchecker` reads the `.olean` files.

## The workflow

The workflow `audit-kernels` of this repository (`.github/workflows/audit-kernels.yml` and `scripts/audit-kernels.sh`) runs on the standard runners of GitHub, with 4 cores, 16 GB of memory and 16 GB of swap. A person starts it by hand after the last run of `audit-build`. The jobs `replay` and `export` first restore the build of A1 from the newest cache of `audit-build`, then get the Mathlib cache (in this order, as in `audit-build`, because the archive of the restore and the Mathlib build do not fit on the disk at the same time), compare every file with the hashes of A1 in `A1-olean.sha256` when that file is in the checkout, and stop when `lake build --no-build MMP` says that a module still needs a build.

The run of `audit-build` that finishes the build does two things for this step after it uploads the records of A1, A2 and A4. It runs the job `export` below on its own build and uploads the export as the artifact `audit-a3-export`, with the log in `audit-records`. Then it tries to save the full build in the cache. With the input `export_run` set to the number of that run, the job `kernel` checks its export, and the job `export` does not run, so the kernels do not need the cache. With the input `replay` set to `no`, the job `replay` does not run.

1. **The replay** (job `replay`). Each module of AxiomMath/MMP and AxiomMath/Stacks in the build is replayed with `replayFromImports` of `leanchecker`: the module's `.olean`, `.olean.server` and `.olean.private` are read, its imports are loaded, and each of its constants is added again with the kernel. `A3/replay.lean` calls that function once for each module of a list, because `leanchecker M` checks every module whose name starts with `M`, and a module such as `StacksFrontier` would then check all of StacksFrontier again. The modules are split into 24 shards, and each shard into 2 processes. Each module gives a line `ok`, `FAIL` or `left` (not reached in 300 minutes) in `replay-SHARD-PROCESS.log`.
2. **The export** (job `export`). `leanexport MMP --` with the seven theorems of A2 writes the theorems and every constant that they use, down to the prelude, Mathlib and AxiomMath/Stacks included. The log has the size and the sha256 of the export.
3. **The kernels** (job `kernel`). The export is checked by the Lean kernel in an empty environment (`leanchecker --from-export`), by `lean4lean --import` and by `nanoda_bin`, which accepts only `propext`, `Classical.choice` and `Quot.sound` as axioms. Each gives `leanchecker.log`, `lean4lean.log` or `nanoda.log`, with the exit code, and a `.time` file with the time and the peak memory.

## What the checks cover and what they do not

- The replay checks the constants of the modules of AxiomMath/MMP and AxiomMath/Stacks, each in the environment of its imports. It takes the `.olean` files of Mathlib and its dependencies as given. Those come from the Mathlib cache of `lake exe cache get`, as in the build of A1.
- The three kernels check every constant that the seven theorems use, Mathlib included, from an empty environment. They do not check the constants of AxiomMath/MMP that the seven theorems do not use.
- `lean4lean` follows the design of the C++ kernel, so it can share a bug of that design. nanoda is the independent check.
- The cache of `audit-build` holds the build for 7 days after its last use, so the workflow must run within 7 days of the last run of the chain, or the build of A1 must be made again.

## The state on 2026-12-09

- Segments 1 to 17 of `audit-build` (runs 46581363601 to 46935223303, 2026-12-01 and 2026-12-02) built 26,173 modules of AxiomMath/MMP and AxiomMath/Stacks: the union of the lines `Built` of their logs, the artifacts `audit-segment-N`. The import graph of the sources at the pinned commits has 27,731 modules under `import MMP` (2,269 of MMP, 25,016 of StacksFrontier and 446 of StacksCore), so 1,558 were left: 1,227 of MMP and 331 of StacksFrontier. This count reads the `import` lines of the sources and is an estimate; the log of `lake build` is the record.
- At the end of segment 17 the build was 8.8 GB of MMP and 97 GB of AxiomMath/Stacks, besides 6.7 GB of Mathlib, and the disk of 145 GB had 5.5 GB free (log of run 46935223303). The cache of that build is about 9 GB.
- Segment 18 lost its runner three times (runs 46962456751, 47028064778 and 47036577264) with `No space left on device` during the restore of the build, before the change of #117. Run 48292404211 of 2026-12-09, with the order of #117, restored it: 11 GB of the disk were in use after the step room, 120 GB after the restore and 127 GB after the Mathlib cache. With 18 GB free, the step swap added no swap file. The run built 689 modules, and `lake build` stopped after 1 hour 55 minutes with `build failed`, because the OOM killer stopped six lean processes. It saved its build (the cache of 10.1 GB) with 11 GB free.
- `StacksFrontier.AlgebraicGeometry.ProjectiveBundle.PresentationTwistComparison` does not build on the standard runner. Built alone in the scope of `MemoryMax=13934M` with no swap, it was killed at 13.7 GB of resident memory after 381 seconds in run 48292404211 and after 321 seconds in run 48322703959 (`oom.txt` of the artifacts `audit-segment-18` and `audit-segment-19`). In segment 17 it was killed among other processes. The modules that import it cannot build.
- Segment 19 (run 48322703959) restored the build of segment 18 with 11 GB free, so again no swap file. It built 156 modules in 54 minutes and ended with 7.7 GB free. The save of its build ran out of disk (`zstd: error 70 : Write error : cannot write block : No space left on device`), so the step after it kept the cache of segment 18 and the chain stopped.
- After segment 18, 861 modules under `import MMP` were left by the count above (848 of MMP and 13 of StacksFrontier, `PresentationTwistComparison` among them), before the 156 of segment 19, which are not in a cache. Segment 18 added about 7 GB for 689 modules.
- So the standard runner cannot finish the build of A1: a disk of 145 GB holds the system, the build of about 112 GB and the Mathlib build of 6.7 GB with about 11 GB free, which leaves no room for a swap file, for the rest of the build and for the archive of the cache, and one module needs more than the 14 GB of memory of the scope. Steps A1, A2, A3 and A4 need a machine with more memory and more disk, such as the large runner of spec 09.4, which is not set up. That is a decision for the owner.
- The run that finishes the build saved no cache before this change, and the jobs of `audit-kernels` take the newest cache of `audit-build`. So they would have restored the build of the last segment that saved one, and stopped at `lake build --no-build MMP`.
- The restore of the full build in each job of the replay would need the archive and the build on the disk at the same time, so the replay needs the larger machine as well. The kernels do not: they check the export of the run that finishes the build.

## What is left

1. The decision of the owner on a machine for the build of A1, with more than the 16 GB of memory of the standard runner and about 200 GB of disk. On such a runner the workflow `audit-build` can go on from the cache of segment 18 (it is kept 7 days after its last use, so until about 2026-12-16), or start again.
2. The last run of the chain of `audit-build`, with the records of A1, A2 and A4, the export and, if the disk allows, the cache of the full build.
3. A run of `audit-kernels` with `export_run` set to that run, and the logs in `A3/`. If the full build is in the cache, the same run does the replay; if not, `replay` set to `no`.
4. If a job of the replay stops at its limit of time, a second run with more shards. If a kernel stops at its limit of time or of memory, this file records the time, the memory and the point where it stopped.
