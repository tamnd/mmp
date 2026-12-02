#!/bin/sh
# Release one version of the four repositories of the project, in sync.
#
# Usage: scripts/release.sh v0.0.2 [N]
#
# N is the number of the milestone issue in tamnd/mmp that the release belongs to. The default is 1 (S0).
#
# The four clones mmp, mmp-agent, mmp-lean and mmp-handbook must be side by side, on main, with no local change.
# The script does these steps:
#   1. mmp-lean: a release PR that moves the Unreleased section of CHANGELOG.md, then the tag and the release.
#   2. mmp-agent: the same. The workflow of the tag attaches the binaries.
#   3. mmp: the same, and the PR also copies records/lean.json from the build of the mmp-lean release.
#      The script uses the mmp binary that the mmp-agent release attaches. It does not build the binary.
#   4. mmp-handbook: the same, and the PR also pins EDITION to the release commits of mmp and mmp-lean.
#      The workflow of the tag builds the PDF and EPUB books and attaches them.
# Each PR has the labels release and type/chore, and the script merges it at once.
set -eu

V=${1:?usage: scripts/release.sh vX.Y.Z}
case $V in v[0-9]*.[0-9]*.[0-9]*) ;; *) echo "the version $V is not of the form vX.Y.Z" >&2; exit 2 ;; esac
MS=${2:-1}
DATE=$(date +%Y-%m-%d)
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
OWNER=tamnd
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
MSTITLE=$(gh issue view "$MS" -R "$OWNER/mmp" --json milestone --jq '.milestone.title // empty')
MSNAME=${MSTITLE%%.*}
if [ -z "$MSTITLE" ]; then echo "the issue $OWNER/mmp#$MS has no milestone" >&2; exit 2; fi

for r in mmp mmp-agent mmp-lean mmp-handbook; do
  cd "$ROOT/$r"
  git switch -q main
  git pull -q --ff-only
  if [ -n "$(git status --porcelain)" ]; then echo "$r has local changes" >&2; exit 1; fi
  if git rev-parse -q --verify "refs/tags/$V" >/dev/null || git ls-remote --exit-code --tags origin "$V" >/dev/null 2>&1; then
    echo "$r has the tag $V already" >&2; exit 1
  fi
done

# Move the Unreleased section of CHANGELOG.md under the heading of the version.
bump_changelog() {
  python3 - "$V" "$DATE" <<'EOF'
import sys
v, d = sys.argv[1], sys.argv[2]
s = open("CHANGELOG.md").read()
if "## Unreleased" not in s:
    sys.exit("CHANGELOG.md has no Unreleased section")
s = s.replace("## Unreleased", f"## Unreleased\n\n## {v} - {d}", 1)
open("CHANGELOG.md", "w").write(s)
EOF
}

# Print the section of the version in CHANGELOG.md.
# GitHub refuses a release body of more than 125000 characters. For a longer section, print a short note with a link to CHANGELOG.md.
notes() {
  awk -v h="## $V - $DATE" '$0 == h {on = 1; next} on && /^## / {exit} on {print}' CHANGELOG.md > "$TMP/full.md"
  if [ "$(wc -c < "$TMP/full.md")" -le 120000 ]; then
    cat "$TMP/full.md"
    return
  fi
  count=$(grep -c '^- ' "$TMP/full.md")
  anchor=$(printf '%s' "$V - $DATE" | tr -d '.' | tr ' ' '-')
  echo "This release has $count changes. The full list is in [CHANGELOG.md](https://github.com/$OWNER/$repo/blob/$V/CHANGELOG.md#$anchor). The list is too long for the release page."
}

# Open the release PR of the current repository, merge it, then tag the merge commit and make the release. Pull main first, because PRs can merge while the script waits for a build.
release_repo() {
  repo=$1
  shift
  git pull -q --ff-only
  git switch -q -c "release-$V"
  bump_changelog
  git add -A
  git commit -q -m "Release $V"
  git push -q -u origin "release-$V"
  cat > "$TMP/body.md" <<EOF
## Summary

This PR releases $V of $repo. It moves the Unreleased section of CHANGELOG.md under the heading $V. The four repositories of the project have the release $V at the same time.

## Milestone

Refers to $OWNER/mmp#$MS ($MSNAME). The four repositories have their releases in sync.

## Checks

- The release script \`scripts/release.sh\` of $OWNER/mmp made this PR.
EOF
  gh pr create -R "$OWNER/$repo" --title "Release $V" --label release --label type/chore --body-file "$TMP/body.md" "$@" >/dev/null
  gh pr merge "release-$V" -R "$OWNER/$repo" --squash --delete-branch
  git switch -q main
  git pull -q --ff-only
  git branch -q -D "release-$V" 2>/dev/null || true
  git tag -a "$V" -m "$repo $V"
  git push -q origin "$V"
  notes > "$TMP/notes.md"
  gh release create "$V" -R "$OWNER/$repo" --verify-tag --title "$repo $V" --notes-file "$TMP/notes.md" >/dev/null
  echo "$repo $V at $(git rev-parse --short HEAD)"
}

# 1. mmp-lean.
cd "$ROOT/mmp-lean"
release_repo mmp-lean
LEAN=$(git rev-parse HEAD)

# 2. mmp-agent.
cd "$ROOT/mmp-agent"
release_repo mmp-agent

# 3. mmp, with the record of the build of the mmp-lean release.
echo "waiting for the build of mmp-lean at $LEAN"
run=""
while [ -z "$run" ]; do
  run=$(gh run list -R "$OWNER/mmp-lean" --workflow build.yml --commit "$LEAN" --event push --limit 1 --json databaseId --jq '.[0].databaseId // empty')
  [ -n "$run" ] || sleep 15
done
gh run watch "$run" -R "$OWNER/mmp-lean" --exit-status --interval 30 >/dev/null
gh run download "$run" -R "$OWNER/mmp-lean" -n lean-record -D "$TMP/lean"
case "$(uname -s)-$(uname -m)" in
  Darwin-arm64) PLAT=darwin_arm64 ;; Darwin-x86_64) PLAT=darwin_amd64 ;;
  Linux-aarch64) PLAT=linux_arm64 ;; Linux-x86_64) PLAT=linux_amd64 ;;
  *) echo "no mmp binary for $(uname -s) $(uname -m)" >&2; exit 1 ;;
esac
ASSET="mmp_${V}_$PLAT.tar.gz"
echo "waiting for the mmp-agent release to attach $ASSET"
until gh release view "$V" -R "$OWNER/mmp-agent" --json assets --jq '.assets[].name' 2>/dev/null | grep -qx "$ASSET"; do sleep 15; done
gh release download "$V" -R "$OWNER/mmp-agent" -p "$ASSET" -p checksums.txt -D "$TMP/bin"
want=$(grep "/$ASSET\$" "$TMP/bin/checksums.txt" | cut -d' ' -f1)
got=$(shasum -a 256 "$TMP/bin/$ASSET" | cut -d' ' -f1)
if [ -z "$want" ] || [ "$want" != "$got" ]; then echo "the checksum of $ASSET does not match" >&2; exit 1; fi
tar -xzf "$TMP/bin/$ASSET" -C "$TMP/bin"
mv "$TMP/bin/mmp_${V}_$PLAT/mmp" "$TMP/mmp"
cd "$ROOT/mmp"
"$TMP/mmp" index -content . -lean "$TMP/lean/lean.json"
"$TMP/mmp" check -content . >/dev/null
if [ -n "$(git status --porcelain records/lean.json)" ]; then
  python3 - "$V" "$(echo "$LEAN" | cut -c1-7)" <<'EOF'
import sys
v, c = sys.argv[1], sys.argv[2]
s = open("CHANGELOG.md").read()
line = f"- `records/lean.json` is the record of the build of mmp-lean {v} at commit {c}.\n"
head = "## Unreleased\n"
i = s.index(head) + len(head)
rest = s[i:]
if rest.startswith("\n### Changed\n\n"):
    s = s[:i] + "\n### Changed\n\n" + line + rest[len("\n### Changed\n\n"):]
else:
    s = s[:i] + "\n### Changed\n\n" + line + rest
open("CHANGELOG.md", "w").write(s)
EOF
fi
release_repo mmp --milestone "$MSTITLE"
MMP=$(git rev-parse HEAD)

# 4. mmp-handbook, pinned to the release commits.
cd "$ROOT/mmp-handbook"
python3 - "$V" "$MMP" "$LEAN" <<'EOF'
import re, sys
v, mmp, lean = sys.argv[1], sys.argv[2], sys.argv[3]
s = open("EDITION").read()
s = re.sub(r"(?m)^version .*$", "version " + v.lstrip("v"), s)
s = re.sub(r"(?m)^mmp .*$", "mmp " + mmp, s)
s = re.sub(r"(?m)^mmp-lean .*$", "mmp-lean " + lean, s)
open("EDITION", "w").write(s)
EOF
release_repo mmp-handbook

echo "the release $V is done in the four repositories"
