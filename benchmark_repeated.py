"""Compile once and aggregate repeated CPU-time measurements; no external dependencies."""
import csv
import io
import statistics
import subprocess
import tempfile
from pathlib import Path

def benchmark(repeats=7):
    if type(repeats) is not int or repeats < 3:
        raise ValueError("At least three repeats are required")
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as d:
        exe = Path(d) / "runtime"
        subprocess.run(["cc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", str(root/"runtime.c"), "-o", str(exe)], check=True)
        groups = {}
        for _ in range(repeats):
            raw = subprocess.check_output([str(exe)], text=True)
            for row in csv.DictReader(io.StringIO(raw)):
                key = (int(row["n"]), int(row["operations"]))
                groups.setdefault(key, []).append(float(row["cpu_seconds"]))
    return [{"n": n, "operations": ops, "repeats": len(times), "median_cpu_seconds": statistics.median(times),
             "min_cpu_seconds": min(times), "max_cpu_seconds": max(times)} for (n,ops),times in sorted(groups.items())]

if __name__ == "__main__":
    import json
    print(json.dumps(benchmark(), indent=2))
