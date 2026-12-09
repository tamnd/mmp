#!/usr/bin/env bash
# The steps of the workflow audit-build: steps A1, A2 and A4 of spec 04.3 on AxiomMath/MMP.
#
#   audit-build.sh room            free disk space on the runner
#   audit-build.sh swap            add a swap file of 5 GB, after the restore of the partial build
#   audit-build.sh build MINUTES   run lake build in src/ for at most MINUTES minutes
#   audit-build.sh unroom          free the swap file and the Mathlib downloads before the save of the cache
#   audit-build.sh record          after a full build: the hashes, the manifest, A2 and A4
#
# The build of AxiomMath/MMP is longer than one job of 6 hours on a standard runner. So each run builds for at most MINUTES minutes, the workflow saves the partial build in the cache, and the next run goes on from it. Lake rebuilds a module only when its trace changes, so a module that one run built is not built again.
#
# The step build writes done=true, done=false or failed=true to $GITHUB_OUTPUT, and the time and memory of the segment to out/segment.txt.
set -euo pipefail

OUT=${OUT:-out}
mkdir -p "$OUT"

case "${1:-}" in
room)
  df -h
  # Segment 14 (run 46863045871) lost its runner with no space left on the disk while it restored the partial build: the build of segment 13 filled the disk of 145 GB to 142 GB.
  # So this step removes more of the preinstalled tools, and the swap file is smaller: the scope of the build may use at most 4 GB of swap, so a swap file of 16 GB was mostly unused.
  # Segment 18 (runs 46962456751 and 47028064778) lost its runner with no space left on the disk while it restored the partial build. The restore needs the archive of about 9.5 GB and the build of about 105 GB on the disk at the same time.
  # So this step adds no swap file, and removes more tools. The step swap adds the swap file after the restore.
  sudo rm -rf /usr/lib/firefox /usr/lib/llvm-* /usr/local/share/vcpkg /usr/share/gradle* /usr/share/apache-maven* /usr/local/n /opt/mssql-tools /usr/share/az_* \
    /usr/local/lib/heroku /home/runner/.rustup /home/runner/.cargo /usr/local/share/edge_driver /usr/local/share/gecko_driver /usr/local/share/chromedriver*
  # Segment 18 lost its runner three times during the restore, with 23 GB in use after the lines above. So the step also removes the other large tools of the runner image that the workflow does not use, and the Docker images.
  sudo rm -rf /usr/local/lib/android /opt/hostedtoolcache /usr/share/dotnet /opt/ghc /usr/local/.ghcup /usr/share/swift /usr/local/share/powershell \
    /usr/local/julia* /opt/az /opt/microsoft /opt/google /usr/local/aws-cli /usr/local/aws-sam-cli /usr/local/share/chromium /usr/lib/jvm \
    /usr/lib/google-cloud-sdk /usr/share/miniconda /opt/pipx /usr/local/lib/node_modules /usr/lib/mono /usr/share/kotlinc /usr/local/bin/minikube
  if command -v docker >/dev/null; then sudo docker system prune -af >/dev/null 2>&1 || true; fi
  sudo apt-get clean || true
  sudo swapoff -a || true
  sudo rm -f /mnt/swapfile /swapfile
  df -h
  free -g
  # The largest directories that are left, for the next change of this step.
  sudo du -xh --max-depth=3 / 2>/dev/null | sort -h | tail -n 25 || true
  ;;
swap)
  # The scope of the build may use at most 4 GB of swap, so a swap file of 5 GB is enough.
  # The build of the last segments is about 106 GB. A swap file on a disk with less than 20 GB free leaves no room for the build, so then the step adds none.
  avail=$(df -BG --output=avail / | tail -1 | tr -dc 0-9)
  if [ "$avail" -lt 20 ]; then
    echo "only ${avail} GB free, so no swap file"
    df -h / | tail -1
    free -g
    exit 0
  fi
  swap=/swapfile2
  if [ "$(stat -c %d /mnt 2>/dev/null)" != "$(stat -c %d /)" ] && [ "$(df -BG --output=avail /mnt 2>/dev/null | tail -1 | tr -dc 0-9)" -gt 8 ] 2>/dev/null; then
    swap=/mnt/swapfile2
  fi
  sudo fallocate -l 5G "$swap"
  sudo chmod 600 "$swap"
  sudo mkswap "$swap" >/dev/null
  sudo swapon "$swap"
  df -h / | tail -1
  free -g
  ;;
unroom)
  # Before the save of the partial build: the archive of the cache needs several GB on the same disk.
  # The swap file of the step room and the downloads of the Mathlib cache are not needed any more.
  df -h / | tail -1
  for f in /swapfile2 /mnt/swapfile2; do
    if [ -f "$f" ]; then sudo swapoff "$f" || true; sudo rm -f "$f"; fi
  done
  rm -rf "$HOME/.cache/mathlib"
  df -h / | tail -1
  ;;
build)
  minutes=${2:?minutes}
  command -v /usr/bin/time >/dev/null || sudo apt-get install -y time >/dev/null
  cd src
  df -h / | tail -1
  du -sh .lake/build .lake/packages/*/.lake/build 2>/dev/null || true
  start=$(date +%s)
  # A lean process that runs out of memory should be killed before the runner agent is, so that the partial build is still saved.
  # Run 45961027917 lost the runner after 53 minutes even with oom_score_adj, because the machine thrashed in swap before the kernel killed anything.
  # So the build runs in a systemd scope with a hard memory limit: the kernel kills a lean process inside the scope, and the runner agent outside it keeps its memory.
  # The default OOMPolicy=stop of a scope stops the whole scope after the first kill. Segments 2 and 3 ended that way after 341 and 424 seconds, with status 124 and no time.txt, so the scope keeps running after a kill.
  echo 1000 > /proc/self/oom_score_adj || true
  mem_kb=$(awk '/MemTotal/ {print $2}' /proc/meminfo)
  limit_mb=$(( mem_kb / 1024 - 2048 ))
  scope=()
  if command -v systemd-run >/dev/null && sudo -n true 2>/dev/null; then
    scope=(sudo systemd-run --quiet --scope -p "MemoryMax=${limit_mb}M" -p MemorySwapMax=4G -p OOMPolicy=continue
      --uid="$(id -u)" --gid="$(id -g)" env PATH="$PATH" HOME="$HOME")
    echo "the build runs in a scope with MemoryMax=${limit_mb}M and MemorySwapMax=4G"
  fi
  # /usr/bin/time writes no record when the timeout stops the build, so a segment that runs out of time had no memory record.
  # A sampler reads the resident memory of the lean processes every 15 seconds: the largest single process and the largest sum.
  (
    set +e
    one=0 sum=0
    while :; do
      read -r a b < <(ps -A -o rss=,comm= | awk '$2 == "lean" { s += $1; if ($1 > m) m = $1 } END { print m + 0, s + 0 }')
      [ "${a:-0}" -gt "$one" ] && one=$a
      [ "${b:-0}" -gt "$sum" ] && sum=$b
      echo "$one $sum" > "../$OUT/mem.txt"
      sleep 15
    done
  ) >/dev/null 2>&1 &
  sampler=$!
  set +e
  # Some modules need more memory than the runner has when lake builds them next to others: segments 6 and 9 lost the same ones to the OOM killer, and so their dependents never built.
  # Each module of audit/axiom-mmp/heavy.txt is built first, alone in the scope, so that it has all the memory. A module already built costs only the check of its trace.
  # The modules that the OOM killer stopped in an earlier segment are in .lake/build/audit-killed.txt, which the cache saves with the build, and they are built alone too.
  : > "../$OUT/build.log"
  touch .lake/build/audit-killed.txt 2>/dev/null || { mkdir -p .lake/build && touch .lake/build/audit-killed.txt; }
  if [ -f ../audit/axiom-mmp/heavy.txt ]; then
    { grep -v '^#' ../audit/axiom-mmp/heavy.txt; cat .lake/build/audit-killed.txt; } | awk 'NF && !seen[$0]++' | while read -r m; do
      [ -n "$m" ] || continue
      left=$(( minutes * 60 - ($(date +%s) - start) - 600 ))
      [ "$left" -gt 0 ] || break
      echo "heavy module $m, alone, at most ${left}s" >> "../$OUT/build.log"
      "${scope[@]}" timeout -k 1m "${left}s" lake build "$m" >> "../$OUT/build.log" 2>&1
      echo "heavy module $m: status $?" >> "../$OUT/build.log"
    done
  fi
  left=$(( minutes * 60 - ($(date +%s) - start) ))
  [ "$left" -gt 60 ] || left=60
  "${scope[@]}" timeout -k 2m "${left}s" /usr/bin/time -v -o "../$OUT/time.txt" lake build >> "../$OUT/build.log" 2>&1
  status=$?
  kill "$sampler" 2>/dev/null
  wait "$sampler" 2>/dev/null
  set -e
  end=$(date +%s)
  # A module whose lean process exited with code 137 was killed, most likely by the OOM killer: the next segments build it alone.
  awk '/^✖ \[[0-9]+\/[0-9]+\] Building / { m = $4; n = NR } /code 137/ && NR - n <= 3 && m != "" { print m; m = "" }' "../$OUT/build.log" > "../$OUT/killed.txt"
  cat "../$OUT/killed.txt" >> .lake/build/audit-killed.txt
  df -h / | tail -1
  du -sh .lake/build .lake/packages/*/.lake/build 2>/dev/null || true
  cd ..
  peak_one='' peak_sum=''
  if [ -f "$OUT/mem.txt" ]; then read -r peak_one peak_sum < "$OUT/mem.txt" || true; fi
  sudo -n dmesg 2>/dev/null | grep -iE "out of memory|oom-kill|killed process" | tail -n 20 > "$OUT/oom.txt" || true
  built=$(grep -cE "^(✔|⚠) \[[0-9]+/[0-9]+\] Built " "$OUT/build.log" || true)
  rss=$(grep "Maximum resident set size" "$OUT/time.txt" 2>/dev/null | awk '{print $NF}' || true)
  {
    echo "segment=${SEGMENT:-1}"
    echo "status=$status"
    echo "seconds=$((end - start))"
    echo "max_rss_kb=${rss:-unknown}"
    echo "peak_lean_rss_kb=${peak_one:-unknown}"
    echo "peak_lean_sum_kb=${peak_sum:-unknown}"
    echo "lines_built=$built"
    echo "oom_kills=$(grep -ciE "killed process" "$OUT/oom.txt" || true)"
    echo "killed=$(tr '\n' ' ' < "$OUT/killed.txt")"
  } > "$OUT/segment.txt"
  cat "$OUT/segment.txt"
  tail -n 30 "$OUT/build.log"
  if [ "$status" -eq 0 ]; then
    echo "done=true" >> "$GITHUB_OUTPUT"
  elif [ "$status" -eq 124 ] || [ "$status" -eq 137 ]; then
    echo "done=false" >> "$GITHUB_OUTPUT"
  elif grep -qE "code 137|signal 9" "$OUT/build.log"; then
    echo "a lean process was killed, most likely for memory; the next segment goes on from the saved build"
    echo "oom=true" >> "$OUT/segment.txt"
    echo "done=false" >> "$GITHUB_OUTPUT"
  else
    grep -n "error" "$OUT/build.log" | head -n 40 || true
    echo "failed=true" >> "$GITHUB_OUTPUT"
  fi
  ;;
record)
  cd src
  git rev-parse HEAD > "../$OUT/commit.txt"
  cp lake-manifest.json "../$OUT/lake-manifest.json"
  cat lean-toolchain > "../$OUT/lean-toolchain"
  # AxiomMath/MMP uses the module system, so a module has three parts: X.olean, X.olean.server and X.olean.private. The proofs are in the private part, so all three are hashed.
  find .lake -type f \( -name '*.olean' -o -name '*.olean.server' -o -name '*.olean.private' \) | LC_ALL=C sort | xargs -d '\n' sha256sum > "../$OUT/olean.sha256"
  wc -l < "../$OUT/olean.sha256"
  du -sh .lake/build .lake/packages/*/.lake/build 2>/dev/null | tee "../$OUT/sizes.txt"
  cp ../audit/axiom-mmp/A2.lean ../audit/axiom-mmp/A4.lean .
  set +e
  lake env lean A2.lean > "../$OUT/A2-axioms.log" 2>&1
  echo "A2 exit $?" | tee -a "../$OUT/A2-axioms.log"
  lake env lean A4.lean > "../$OUT/A4.log" 2>&1
  echo "A4 exit $?" | tee -a "../$OUT/A4.log"
  set -e
  [ -f A4.json ] && cp A4.json "../$OUT/A4.json"
  cat "../$OUT/A2-axioms.log" "../$OUT/A4.log"
  ;;
*)
  sed -n '2,10p' "$0"
  exit 2
  ;;
esac
