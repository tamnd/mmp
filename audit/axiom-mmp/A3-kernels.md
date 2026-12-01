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

The workflow `audit-kernels` of this repository (`.github/workflows/audit-kernels.yml` and `scripts/audit-kernels.sh`) runs on the standard runners of GitHub, with 4 cores, 16 GB of memory and 16 GB of swap. A person starts it by hand after the last run of `audit-build`. Every job first restores the build of A1 from the cache of `audit-build`, gets the Mathlib cache, compares every file with the hashes of A1 in `A1-olean.sha256` when that file is in the checkout, and stops when `lake build --no-build MMP` says that a module still needs a build.

1. **The replay** (job `replay`). Each module of AxiomMath/MMP and AxiomMath/Stacks in the build is replayed with `replayFromImports` of `leanchecker`: the module's `.olean`, `.olean.server` and `.olean.private` are read, its imports are loaded, and each of its constants is added again with the kernel. `A3/replay.lean` calls that function once for each module of a list, because `leanchecker M` checks every module whose name starts with `M`, and a module such as `StacksFrontier` would then check all of StacksFrontier again. The modules are split into 24 shards, and each shard into 2 processes. Each module gives a line `ok`, `FAIL` or `left` (not reached in 300 minutes) in `replay-SHARD-PROCESS.log`.
2. **The export** (job `export`). `leanexport MMP --` with the seven theorems of A2 writes the theorems and every constant that they use, down to the prelude, Mathlib and AxiomMath/Stacks included. The log has the size and the sha256 of the export.
3. **The kernels** (job `kernel`). The export is checked by the Lean kernel in an empty environment (`leanchecker --from-export`), by `lean4lean --import` and by `nanoda_bin`, which accepts only `propext`, `Classical.choice` and `Quot.sound` as axioms. Each gives `leanchecker.log`, `lean4lean.log` or `nanoda.log`, with the exit code, and a `.time` file with the time and the peak memory.

## What the checks cover and what they do not

- The replay checks the constants of the modules of AxiomMath/MMP and AxiomMath/Stacks, each in the environment of its imports. It takes the `.olean` files of Mathlib and its dependencies as given. Those come from the Mathlib cache of `lake exe cache get`, as in the build of A1.
- The three kernels check every constant that the seven theorems use, Mathlib included, from an empty environment. They do not check the constants of AxiomMath/MMP that the seven theorems do not use.
- `lean4lean` follows the design of the C++ kernel, so it can share a bug of that design. nanoda is the independent check.
- The cache of `audit-build` holds the build for 7 days after its last use, so the workflow must run within 7 days of the last run of the chain, or the build of A1 must be made again.

## What is left

1. The last run of the chain of `audit-build`.
2. A run of `audit-kernels`, and the logs in `A3/`.
3. If a job of the replay stops at its limit of time, a second run with more shards. If a kernel stops at its limit of time or of memory, this file records the time, the memory and the point where it stopped.
