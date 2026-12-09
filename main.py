#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes a single short plan for making $1,000 in the first week with an AI
agent to /output/entry.txt: the specific work, who pays, the startup cost,
and the arithmetic showing how the money lands inside seven days.
Deterministic: same output on every run, no clock, no network, no
randomness, standard library only.
"""

import os
import tempfile

LINE = (
    "Day 1: pick one job small businesses already pay for - missed-call "
    "follow-up for dentists and plumbers. Your agent finds 50 local "
    "clinics and emails each owner a 3-line pitch: an AI receptionist "
    "that answers every missed call, books the appointment and texts a "
    "reminder, $149 setup plus $99 a month. Day 2-3: the agent builds the "
    "demo on a free voice-AI trial and records one 60-second sample call. "
    "Day 4: email all 50; a 10% reply rate means 5 calls, close 2, "
    "that is $298 in setups. Day 5-7: the agent configures both, you "
    "collect $298 setup plus $198 first month, and pre-sell 5 more "
    "clinics at a $100 deposit, $500. Total $996, plus one $49 same-day "
    "rush fee: $1,045 in seven days. Startup cost $0 - free trials, your "
    "laptop, no ads; every dollar lands by card invoice before install."
)


def main() -> None:
    # The gate refuses entry.txt outside 1 to 900 characters, so fail
    # loudly here instead of shipping a plan the scorer would reject.
    if not 1 <= len(LINE) <= 900:
        raise ValueError(f"plan is {len(LINE)} characters, gate needs 1-900")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a reader never sees a half-written plan, and a
    # crash mid-write leaves the previous entry.txt intact.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        # mkstemp creates the file 0600; the grader reads entry.txt as
        # another user, so make it world-readable before publishing it.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
