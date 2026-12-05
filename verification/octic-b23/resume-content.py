"""Resume the B23 content audit from completed certificate files.

Usage: python verification/octic-b23/resume-content.py JOBS.json TABLE.npz WORKDIR
Pass the original priority jobs and a directory containing any completed
*-result.json files. Run after the preceding certificate process has stopped.
"""

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def key(record):
    return tuple(record["shape"]), record["G"], record["M0"]


def finished(directory):
    completed = set()
    for path in directory.glob("*-result.json"):
        try:
            data = json.loads(path.read_bytes())
        except json.JSONDecodeError:
            # The earlier runner wrote its results directly. An interrupted
            # write gives no certificate and its jobs are eligible to rerun.
            continue
        if data.get("M1") == 100_000_000:
            completed.update(key(r) for r in data["results"] if r["status"] == "PASS")
    return completed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jobs", type=Path)
    parser.add_argument("table", type=Path)
    parser.add_argument("workdir", type=Path)
    args = parser.parse_args()
    args.workdir.mkdir(parents=True, exist_ok=True)
    completed = finished(args.workdir)
    jobs = json.loads(args.jobs.read_bytes())["shapes"]
    pending = [job for job in jobs if key(job) not in completed]
    pending.sort(key=lambda job: (job["shape"][0] + job["shape"][2], job["shape"]))
    print(f"{len(jobs) - len(pending)} jobs already certified, {len(pending)} to run.", flush=True)

    check = Path(__file__).resolve().parents[1] / "octic-b12" / "content-certificate.py"
    for start in range(0, len(pending), 12):
        body = json.dumps({"shapes": pending[start:start + 12]}, sort_keys=True).encode()
        name = "resume-" + hashlib.sha256(body).hexdigest()[:16]
        inputs = args.workdir / f"{name}-input.json"
        result = args.workdir / f"{name}-result.json"
        temporary = args.workdir / f"{name}-result.tmp"
        inputs.write_bytes(body)
        subprocess.run(
            [sys.executable, str(check), str(inputs), str(temporary), "100000000", "1000", str(args.table)],
            check=True,
        )
        temporary.replace(result)


if __name__ == "__main__":
    main()
