"""Replay the 2026 timetable studies using the archived Swift source or a checkout."""

import csv
import hashlib
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def run_study(name, sources, work, *args):
    binary = work / name
    command = ["swiftc", "-module-cache-path", work / "cache",
               *sources, ROOT / name / "main.swift", "-o", binary]
    subprocess.run(command, cwd=work, check=True)
    return subprocess.check_output([binary, *args], cwd=work)


def archived_swift(work):
    source = "Archive/adhan/adhan-swift-057c9d1.tar.gz"
    checksum = next(line.split()[0] for line in (ROOT / "SHA256SUMS").read_text().splitlines()
                    if line.endswith("  " + source))
    path = ROOT / source
    if not path.exists():
        sys.exit("Supply a path to the Swift checkout or restore the offline archive.")
    if hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
        sys.exit("Swift archive checksum mismatch.")
    subprocess.run(["tar", "-xzf", path, "-C", work], check=True)
    return work


def replay(work):
    repo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else archived_swift(work)
    sources = sorted((repo / "Sources").rglob("*.swift"))
    fixture = repo / "Tests/Resources/Times/Jakarta-Indonesia.json"
    for file in ("published.csv", "locations.csv"):
        (work / file).write_bytes((ROOT / "Malaysia" / file).read_bytes())
    (work / "times.txt").write_bytes(run_study("Malaysia", sources, work))
    subprocess.run([sys.executable, ROOT / "Malaysia/analyze.py"], cwd=work,
                   check=True, stdout=subprocess.DEVNULL)
    if read_csv(work / "summary.csv") != read_csv(ROOT / "Malaysia/summary.csv"):
        sys.exit("The Malaysia study summary changed.")
    for file in ("daily.csv", "times.txt"):
        saved = ROOT / "Archive/malaysia" / file
        if saved.exists() and saved.read_text() != (work / file).read_text():
            sys.exit(f"Malaysia daily output changed in {file}.")
    rows = read_csv(work / "daily.csv")
    print(f"Malaysia matched the saved summary across {len(rows):,} comparisons.")
    (work / "differences.csv").write_bytes(run_study("Indonesia", sources, work, fixture))
    jakarta = read_csv(work / "differences.csv")
    if jakarta != read_csv(ROOT / "Indonesia/differences.csv"):
        sys.exit("Jakarta daily differences changed.")
    print(f"Jakarta matched the saved differences for {len(jakarta)} days.")
    for field in ("sunrise", "floor_minus3", "floor_minus2", "one_degree_floor_minus2"):
        counts = Counter(row[field] for row in jakarta)
        print(f"{field}  {counts['-1']} early, {counts['0']} exact, {counts['1']} late")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        replay(Path(directory))
