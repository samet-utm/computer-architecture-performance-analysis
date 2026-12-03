"""Recompute ROB summaries from authorized, headered Part A CSV exports.
Portfolio analysis helper added in December 2026; not original simulator code.
"""
import argparse
import csv
from pathlib import Path
from statistics import median
from collections import defaultdict


def summarize(data_dir):
    for name in ("astar", "mcf", "hmmer"):
        groups = defaultdict(list)
        with (data_dir / f"{name}.csv").open(newline="") as f:
            for row in csv.DictReader(f):
                epi = float(row["total_power_W"]) * float(row["cycles"]) / float(row["committed_instructions"])
                groups[int(row["ROB"])].append((float(row["IPC"]), epi))
        for rob, values in sorted(groups.items()):
            yield [name, rob, len(values), f"{median(v[0] for v in values):.8f}", f"{median(v[1] for v in values):.8f}"]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.output.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["workload", "ROB_entries", "count", "median_IPC", "median_EPI_nJ_per_instruction"])
        writer.writerows(summarize(args.data_dir))
