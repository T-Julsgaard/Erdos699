#!/usr/bin/env bash
# Timestamp a private snapshot of the committed research with OpenTimestamps.
#
# Usage (from the repository root, in Git Bash):  bash tools/stamp-snapshot.sh [commit]
#
# 1. Writes `git archive` of the commit (default HEAD) to ../Erdos699-snapshots/.
#    The tar's pax header records the full commit id. Keep this file: the proof
#    is only checkable against these exact bytes.
# 2. Runs `ots stamp` on the tar. Only its SHA-256 digest leaves this machine.
# 3. Copies the .ots proof into timestamps/ and appends a line to the manifest.
#
# A fresh proof is "pending" until the calendars anchor it in Bitcoin (a few
# hours). Then run:  bash tools/stamp-snapshot.sh --upgrade
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

git_bin=$(command -v git || ls -d /c/Users/*/AppData/Local/GitHubDesktop/app-*/resources/app/git/cmd/git.exe 2>/dev/null | sort -V | tail -1)
[ -n "$git_bin" ] || { echo "git not found" >&2; exit 1; }
# tools/ots_win.py fixes the client's OpenSSL lookup on Windows.
ots() { py "$root/tools/ots_win.py" "$@"; }
ots --version >/dev/null || { echo "ots not working: py -m pip install --user opentimestamps-client" >&2; exit 1; }

snapshots="$root/../Erdos699-snapshots"
mkdir -p "$snapshots" timestamps

if [ "${1:-}" = "--upgrade" ]; then
  for proof in timestamps/*.ots; do
    ots upgrade "$proof" || true
    rm -f "$proof.bak"   # the client keeps the pre-upgrade proof; the upgraded one contains it
    tar="$snapshots/$(basename "$proof" .ots)"
    [ -f "$tar" ] && ots verify -f "$tar" "$proof" || true
  done
  exit 0
fi

commit=$("$git_bin" rev-parse "${1:-HEAD}")
short=${commit:0:7}
day=$("$git_bin" show -s --format=%cs "$commit")
name="erdos699-$day-$short.tar"
tar="$snapshots/$name"

[ -e "$tar" ] && { echo "$tar already exists" >&2; exit 1; }
"$git_bin" archive --format=tar -o "$tar" "$commit"
digest=$(sha256sum "$tar" | cut -d' ' -f1)

ots stamp "$tar"
mv "$tar.ots" "timestamps/$name.ots"

manifest=timestamps/manifest.md
[ -f "$manifest" ] || printf '%s\n' \
  '# Timestamp manifest' '' \
  'Each row is a private snapshot made by `tools/stamp-snapshot.sh`. The tar lives outside the repository in `../Erdos699-snapshots/`. Proofs stay pending for a few hours until Bitcoin anchors them; then run `bash tools/stamp-snapshot.sh --upgrade`. Verify with `ots verify -f <tar> timestamps/<tar>.ots` (on this machine `py tools/ots_win.py verify ...`).' '' \
  '| Stamped (UTC) | Commit | Snapshot | SHA-256 |' '| --- | --- | --- | --- |' > "$manifest"
printf '| %s | `%s` | `%s` | `%s` |\n' "$(date -u +%Y-%m-%dT%H:%MZ)" "$commit" "$name" "$digest" >> "$manifest"

echo "Stamped $name"
echo "SHA-256 $digest"
echo "Proof   timestamps/$name.ots (pending until anchored; upgrade later with --upgrade)"
