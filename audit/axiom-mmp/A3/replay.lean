/-
Step A3 of spec 04.3: the replay of the build of step A1 of AxiomMath/MMP in `leanchecker`.

Since Lean v4.28.0, lean4checker is part of the toolchain as `leanchecker`. For one module, `leanchecker` reads the module's `.olean` with its parts `.olean.server` and `.olean.private`, imports the modules that it imports, and adds each constant of the module to that environment again with the kernel (`replayFromImports` of `LeanChecker`). But `leanchecker M` checks every module whose name starts with `M`, so a module such as `StacksFrontier` would check all of StacksFrontier again. This file calls the same function `replayFromImports` of the toolchain once for each module of a list, so that each module is checked exactly once.

The workflow audit-kernels of tamnd/mmp runs this file with `lake env lean` in the build of step A1. The list is the file named by `A3_MODULES`, one module on each line. When `A3_SECONDS` seconds have passed since the start, the modules that are left are listed as `left` and not checked. Each checked module gives a line `ok` or `FAIL` in the file named by `A3_LOG`, written as the replay goes, so that a run that is stopped keeps its log.
-/
import LeanChecker

open Lean

namespace AuditA3

unsafe def run : IO Unit := do
  initSearchPath (← findSysroot)
  let file := (← IO.getEnv "A3_MODULES").getD "modules.txt"
  let budget := ((← IO.getEnv "A3_SECONDS").bind String.toNat?).getD 0
  let mods := (← IO.FS.lines file).filter (· != "")
  let start ← IO.monoMsNow
  let out ← IO.FS.Handle.mk ((← IO.getEnv "A3_LOG").getD "replay.log") .append
  let mut ok := 0
  let mut bad := 0
  let mut left := 0
  for m in mods do
    let t ← IO.monoMsNow
    if budget != 0 && t - start ≥ budget * 1000 then
      left := left + 1
      out.putStrLn s!"left {m}"
      continue
    try
      replayFromImports m.toName
      ok := ok + 1
      out.putStrLn s!"ok {m} {(← IO.monoMsNow) - t}ms"
    catch e =>
      bad := bad + 1
      out.putStrLn s!"FAIL {m}: {e}"
    out.flush
  out.putStrLn s!"modules {mods.size}, ok {ok}, failed {bad}, left {left}"
  if bad > 0 || left > 0 then
    throw <| IO.userError s!"{bad} modules failed and {left} modules were not checked"

end AuditA3

#eval AuditA3.run
