"""Check the in-page model (assets/model-live.js) against materials/larkspur.py. Internal.

Run: python3 materials/compare_model.py            (exit 0 when every number agrees)
     python3 materials/compare_model.py --plant    (plants one error in a copy of the JS; must exit 1)
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import larkspur  # noqa: E402

ROOT = larkspur.ROOT


def js_numbers(js_src: str) -> dict:
    data = (ROOT / "assets" / "model-data.js").read_text()
    prog = """
var window = globalThis;
%s
%s
var M = globalThis.MODEL, L = globalThis.LARKSPUR;
var all = {}; L.note.forEach(function (n) { all[n[0]] = n[2]; });
var out = { key: M.keyNumbers(),
  scribe_full: M.scoreScribe(all, Object.keys(L.omitted)),
  scribe_none: M.scoreScribe({}, []),
  claims_full: M.scoreClaims(L.claims.filter(function (c) { return c[2]; }).map(function (c) { return c[0]; })),
  claims_all: M.scoreClaims(L.claims.map(function (c) { return c[0]; })) };
process.stdout.write(JSON.stringify(out));
""" % (data, js_src)
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(prog)
    r = subprocess.run(["node", f.name], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def diff(a, b, path="", out=None, tol=1e-9):
    out = [] if out is None else out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{path}.{k}: missing on one side")
            else:
                diff(a[k], b[k], f"{path}.{k}", out, tol)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append(f"{path}: length {len(a)} vs {len(b)}")
        for i, (x, y) in enumerate(zip(a, b)):
            diff(x, y, f"{path}[{i}]", out, tol)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if abs(a - b) > tol * max(1, abs(a)):
            out.append(f"{path}: {a} vs {b}")
    elif a != b:
        out.append(f"{path}: {a!r} vs {b!r}")
    return out


def main() -> int:
    src = (ROOT / "assets" / "model-live.js").read_text()
    if "--plant" in sys.argv:
        src = src.replace("t - 1e-12", "t + 0.001", 1)
    js = js_numbers(src)
    py = json.loads(json.dumps(larkspur.key_numbers()))
    bad = diff(py, js["key"], "key", tol=1e-7)
    n_ok = len(larkspur.NOTE)
    s = js["scribe_full"]
    if len(s["right"]) != n_ok or len(s["found"]) != len(larkspur.OMITTED) or s["extra"] or len(s["harmFound"]) != len(larkspur.HARM):
        bad.append(f"scribe full answers do not score full: {s}")
    s0 = js["scribe_none"]
    if s0["right"] or s0["found"] or s0["harmFound"]:
        bad.append(f"empty scribe answers score something: {s0}")
    c = js["claims_full"]
    if len(c["found"]) != 6 or c["extra"] or c["missed"]:
        bad.append(f"claims full flags do not score 6: {c}")
    if len(js["claims_all"]["extra"]) != 6:
        bad.append("flagging every claim should give 6 extra")
    nthr = len(larkspur.THRESHOLDS)
    print(f"2 sites x {nthr} thresholds (as built and recalibrated), AUC, calibration, 15 schedules, scribe and claim scoring: "
          f"{len(bad)} differ")
    for b in bad[:12]:
        print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
