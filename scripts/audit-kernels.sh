#!/usr/bin/env bash
# The steps of the workflow audit-kernels: step A3 of spec 04.3 on the build of step A1 of AxiomMath/MMP.
#
#   audit-kernels.sh verify                         check the restored build against the hashes of A1 and that nothing needs a rebuild
#   audit-kernels.sh replay SHARD SHARDS PROCS MIN  replay the modules of one shard in leanchecker, PROCS at a time, for at most MIN minutes
#   audit-kernels.sh export                         export the closure of the seven theorems of A2 with leanexport, also in the run of audit-build that finishes the build
#   audit-kernels.sh kernel NAME MIN                check the export with the kernel NAME (leanchecker, lean4lean or nanoda) for at most MIN minutes
#
# The build is in src/, as in the workflow audit-build. The logs go to out/A3/, and the workflow uploads them.
set -euo pipefail

OUT=${OUT:-out}/A3
mkdir -p "$OUT"
HASHES=audit/axiom-mmp/A1-olean.sha256
THEOREMS=(
  MMP.Fourfold.Program.IsMaximal.isNefOnCurves_or_isMoriFibreSpace
  MMP.Fourfold.Program.isContinuableRay
  MMP.Fourfold.Program.n_ne_top_of_isAlgClosed
  MMP.Fourfold.projectiveLowerLogMMP_three
  MMP.Mori.subsingleton_derivedCohomologyOverField_divisorialSheaf_neg
  MMP.Fourfold.rationalBirationalProgramProperty_two
  MMP.Mori.IsKltPair.exists_relativeClosedConeOfCurves_eq_add_hull
)

# The modules of AxiomMath/MMP and AxiomMath/Stacks in the build, one name on each line, sorted.
modules() {
  for d in src/.lake/build/lib/lean src/.lake/packages/Stacks/.lake/build/lib/lean; do
    [ -d "$d" ] || continue
    (cd "$d" && find . -type f -name '*.olean' | sed -e 's|^\./||' -e 's|\.olean$||' -e 's|/|.|g')
  done | LC_ALL=C sort -u
}

case "${1:-}" in
verify)
  # The replay is of the build of A1 only if the files are the same. The hashes of A1 cover the .olean files and their parts .olean.server and .olean.private.
  if [ -f "$HASHES" ]; then
    (cd src && sha256sum -c --quiet "../$HASHES") > "$OUT/verify.log" 2>&1 && echo "all files match $HASHES" | tee -a "$OUT/verify.log"
  else
    echo "$HASHES is not in this checkout, so the files are not compared with the build of A1" | tee "$OUT/verify.log"
  fi
  # A partial build in the cache must not be replayed as if it were the full one.
  (cd src && lake build --no-build MMP) >> "$OUT/verify.log" 2>&1 || {
    tail -n 20 "$OUT/verify.log"
    echo "::error::the restored build is not complete"
    exit 1
  }
  echo "the build is complete" | tee -a "$OUT/verify.log"
  ;;
replay)
  shard=${2:?shard} shards=${3:?shards} procs=${4:?procs} minutes=${5:?minutes}
  modules > "$OUT/modules.txt"
  echo "$(wc -l < "$OUT/modules.txt") modules of AxiomMath/MMP and AxiomMath/Stacks; shard $shard of $shards"
  # The shard is every SHARDS-th module, and the shard is split again between PROCS processes.
  awk -v s="$shard" -v n="$shards" 'NR % n == s % n' "$OUT/modules.txt" > "$OUT/shard-$shard.txt"
  pids=()
  for p in $(seq 1 "$procs"); do
    awk -v p="$p" -v n="$procs" 'NR % n == p % n' "$OUT/shard-$shard.txt" > "$OUT/shard-$shard-$p.txt"
    log="$OUT/replay-$shard-$p.log"
    : > "$log"
    (cd src && A3_MODULES="../$OUT/shard-$shard-$p.txt" A3_LOG="../$log" A3_SECONDS=$((minutes * 60)) \
      /usr/bin/time -v -o "../$OUT/replay-$shard-$p.time" lake env lean ../audit/axiom-mmp/A3/replay.lean) > "$OUT/replay-$shard-$p.out" 2>&1 &
    pids+=("$!")
  done
  failed=0
  for pid in "${pids[@]}"; do
    wait "$pid" || failed=1
  done
  cat "$OUT"/replay-"$shard"-*.log | grep -E "^(FAIL|left|modules) " || true
  grep -h "Maximum resident set size" "$OUT"/replay-"$shard"-*.time || true
  exit "$failed"
  ;;
export)
  leanexport="$(cd src && lean --print-prefix)/bin/leanexport"
  {
    echo "leanexport: $leanexport"
    echo "theorems: ${THEOREMS[*]}"
  } > "$OUT/export.log"
  # leanexport writes the theorems and every constant that they use, down to the prelude, in the NDJSON format.
  # The export goes straight into zstd, because the run of audit-build that finishes the build has little disk left.
  zst=$RUNNER_TEMP/export.ndjson.zst
  df -h / | tail -1 | tee -a "$OUT/export.log"
  (cd src && /usr/bin/time -v -o "../$OUT/export.time" lake env "$leanexport" MMP -- "${THEOREMS[@]}") 2>> "$OUT/export.log" |
    zstd -q -T0 -10 --long=27 -o "$zst"
  {
    echo "lines: $(zstd -dc --long=27 "$zst" | wc -l)"
    echo "bytes: $(zstd -dc --long=27 "$zst" | wc -c)"
    echo "sha256: $(zstd -dc --long=27 "$zst" | sha256sum | cut -d' ' -f1)"
    { zstd -dc --long=27 "$zst" || true; } | head -n 1
    ls -l "$zst"
  } | tee -a "$OUT/export.log"
  grep -E "Elapsed|Maximum resident" "$OUT/export.time" || true
  ;;
kernel)
  name=${2:?kernel} minutes=${3:?minutes}
  prefix=$HOME/.elan/toolchains/leanprover--lean4---v4.35.0
  export_file=$RUNNER_TEMP/export.ndjson
  zstd -q -d --long=27 "$RUNNER_TEMP/export.ndjson.zst" -o "$export_file"
  echo "sha256 of the export: $(sha256sum "$export_file" | cut -d' ' -f1)" > "$OUT/$name.log"
  case "$name" in
  leanchecker) cmd=("$prefix/bin/leanchecker" --from-export "$export_file") ;;
  lean4lean) cmd=("$prefix/bin/lean4lean" --import "$export_file") ;;
  nanoda)
    # The configuration of lake comparator for an external kernel, with a larger stack for each worker.
    cat > "$RUNNER_TEMP/nanoda.json" <<EOF
{"export_file_path": "$export_file", "use_stdin": false, "num_threads": 4, "stack_size_bytes": 268435456,
 "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"], "unpermitted_axiom_hard_error": true,
 "nat_extension": true, "string_extension": true, "print_axioms": true, "print_success_message": true}
EOF
    cat "$RUNNER_TEMP/nanoda.json" >> "$OUT/$name.log"
    nanoda=$RUNNER_TEMP/nanoda_lib/target/release/nanoda_bin
    [ -x "$nanoda" ] || nanoda=$prefix/bin/nanoda_bin
    echo "nanoda: $nanoda" >> "$OUT/$name.log"
    cmd=("$nanoda" "$RUNNER_TEMP/nanoda.json")
    ;;
  *)
    echo "unknown kernel $name"
    exit 2
    ;;
  esac
  echo "command: ${cmd[*]}" >> "$OUT/$name.log"
  set +e
  timeout -k 1m "$((minutes * 60))s" /usr/bin/time -v -o "$OUT/$name.time" "${cmd[@]}" >> "$OUT/$name.log" 2>&1
  status=$?
  set -e
  echo "exit $status" | tee -a "$OUT/$name.log"
  tail -n 20 "$OUT/$name.log"
  grep -E "Elapsed|Maximum resident" "$OUT/$name.time" || true
  # The verdict is the exit code. The log is also read for the words of a rejection by leanchecker and lean4lean.
  if [ "$status" -ne 0 ] || grep -qE "found a problem|rejects the solution" "$OUT/$name.log"; then
    exit 1
  fi
  ;;
*)
  sed -n '2,9p' "$0"
  exit 2
  ;;
esac
