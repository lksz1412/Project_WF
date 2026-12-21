"""Run named chat setup cases without repeating unaffected cases."""
import runpy
import sys
from pathlib import Path
repo = Path(__file__).resolve().parents[5]
suite = runpy.run_path(str(repo / "Collection/tests/chatsetup/run.py"))
names = set(sys.argv[1:])
selected = [fn for fn in suite["CASES"] if fn.__name__ in names]
assert len(selected) == len(names), "unknown case name"
suite["main"].__globals__["CASES"] = selected
raise SystemExit(suite["main"]())
