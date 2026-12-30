"""Regenerate in a new sibling directory. The checked-in results are read only."""
import csv
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

source = Path(__file__).resolve().parent
name = sys.argv[1] if len(sys.argv) > 1 else "replay-output"
if not name or Path(name).name != name or name in (".", ".."):
    raise SystemExit("Choose a relative directory name.")
target = source / name
target.mkdir(exist_ok=False)
for file in source.glob("*.py"):
    if file.name != "replay.py":
        shutil.copyfile(file, target / file.name)

def run(args, log=None):
    with (target / (log or "replay.log")).open("a", encoding="utf-8") as stream:
        subprocess.run([sys.executable, *args.split()], cwd=target, stdout=stream,
                       stderr=subprocess.STDOUT, check=True)

for job in ("search.py", "flip.py", "extend.py", "verify_extension.py", "front.py",
            "check_front.py", "suffix.py", "local_star.py", "accretion.py",
            "collision_check.py", "strip_check.py", "many_forks.py b17",
            "many_forks.py panel 0 48", "fork_summary.py", "pace.py 0 48",
            "fork24_kinds.py", "matched.py 0 48", "matched_summary.py"):
    print(job, flush=True)
    run(job)
run("pace_summary.py","pace-summary.txt")

def equal(a,b):
    if isinstance(a,dict):
        return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list):
        return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if isinstance(a,float):
        return math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-11)
    return a==b

for file in sorted(source.glob("*.json")):
    if not equal(json.loads(file.read_text()),json.loads((target/file.name).read_text())):
        raise SystemExit("Result differs: "+file.name)
for file in source.glob("*.csv"):
    with file.open(newline="") as a,(target/file.name).open(newline="") as b:
        if list(csv.reader(a))!=list(csv.reader(b)):
            raise SystemExit("Table differs: "+file.name)
print("All committed JSON results and CSV tables reproduced.")
