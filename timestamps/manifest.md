# Timestamp manifest

Each row is a private snapshot made by `tools/stamp-snapshot.sh`. The tar lives outside the repository in `../Erdos699-snapshots/`. Proofs stay pending for a few hours until Bitcoin anchors them; then run `bash tools/stamp-snapshot.sh --upgrade`. Verify with `ots verify -f <tar> timestamps/<tar>.ots` (on this machine `py tools/ots_win.py verify ...`).

| Stamped (UTC) | Commit | Snapshot | SHA-256 |
| --- | --- | --- | --- |
| 2026-12-04T18:12Z | `8d3f6dfab03d6c69640133fa645cbe252b582bcc` | `erdos699-2026-12-04-8d3f6df.tar` | `9611d2524e3940fb0e67b39bdea095be6000f778f1359ed7fc0d7de4efc8ff0c` |
