#!/usr/bin/env python3
"""Verify that a Lean audit file uses no sorryAx or non-standard axioms outside {propext, Classical.choice, Quot.sound}."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check_lean_axioms.py <Audit.lean>")
        return 2
    audit_path = Path(sys.argv[1])
    proc = subprocess.run(["lake", "env", "lean", str(audit_path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = proc.stdout + proc.stderr
    if proc.returncode != 0:
        print(txt)
        return 1
    seen = 0
    bad = []
    for line in txt.splitlines():
        m = re.match(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[(.*)\])", line.strip())
        if not m:
            continue
        seen += 1
        axs = {a.strip() for a in (m.group(3) or "").split(",") if a.strip()}
        extra = sorted(axs - ALLOWED)
        if extra:
            bad.append((m.group(1), extra))
    if seen == 0 or bad:
        print(f"FAIL: seen={seen} bad={bad}")
        return 1
    print(f"PASS: {seen} theorems audited, 0 axioms outside {sorted(ALLOWED)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
