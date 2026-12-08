"""Run the checks from a checkout, without network access or data changes."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
commands = [
    "dedekind/certify.py",
    "dedekind/parity.py",
    "dedekind/count.py --audit",
    "fixed-points/check.py",
    "fixed-points/sections.py",
    "reconstruction/twins.py",
    "removable-pairs/boundary.py",
    "cover-graphs/winding.py",
    "products/check.py",
    "reconstruction/burnside.py",
    "reconstruction/obstruction.py",
    "reconstruction/check.py 5 5",
    "reconstruction/check.py 6 5",
    "reconstruction/check.py 6 6",
    "removable-pairs/check.py",
    "cover-graphs/check.py",
]


def verify(cmd):
    script, *args = cmd.split()
    print(f"Running {cmd}", flush=True)
    subprocess.run(
        [sys.executable, "-B", str(root / script), *args],
        cwd=(root / script).parent,
        check=True,
    )


if __name__ == "__main__":
    import concurrent.futures

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(verify, commands))
    print("All checks passed.")
