#!/usr/bin/env python3
"""Example experiment: the pattern to copy for real ones.

It draws losses for a few replications, writes one CSV row per
replication to ``results/``, records how it was run next to the
output, and saves a figure to ``figures/``. Nothing is written to
the repository root.

Usage::

    python scripts/run_example.py
    python scripts/run_example.py --seed 7 --reps 50
"""

import argparse
import json
import logging
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

from projectname import empirical_risk, make_rng

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
log = logging.getLogger(__name__)


def git_commit():
    """Current commit of the repository, marked if it is dirty."""
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain"], cwd=ROOT,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"
    return commit + ("-dirty" if dirty else "")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20260101)
    parser.add_argument("--reps", type=int, default=20)
    parser.add_argument("--size", type=int, default=100)
    parser.add_argument("--name", default="example")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(message)s"
    )

    rows = []
    for rep in range(args.reps):
        rng = make_rng(args.seed, rep)
        losses = rng.exponential(scale=1.0, size=args.size)
        mean, stderr = empirical_risk(losses)
        rows.append({"rep": rep, "risk": mean, "stderr": stderr})
    frame = pd.DataFrame(rows)

    out = ROOT / "results" / args.name
    out.mkdir(parents=True, exist_ok=True)
    frame.to_csv(out / "risks.csv", index=False)
    run = {
        "script": Path(__file__).name,
        "args": vars(args),
        "commit": git_commit(),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "finished": datetime.now(timezone.utc).isoformat(),
        "command": " ".join(sys.argv),
    }
    (out / "run.json").write_text(json.dumps(run, indent=2) + "\n")

    figures = ROOT / "figures"
    figures.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.errorbar(
        frame["rep"], frame["risk"], yerr=1.96 * frame["stderr"],
        fmt="o", capsize=2,
    )
    ax.set_xlabel("Replication")
    ax.set_ylabel("Empirical risk")
    fig.tight_layout()
    fig.savefig(figures / f"{args.name}-risk.pdf")

    log.info(
        "%d replications, mean risk %.3f; wrote %s",
        args.reps, frame["risk"].mean(), out.relative_to(ROOT),
    )


if __name__ == "__main__":
    main()
