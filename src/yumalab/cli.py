"""CLI: python -m yumalab analyze|scenario <snapshot.json> [--out report.html]"""
import argparse, json, sys
from pathlib import Path
from .core import Snapshot, analyze, scenario
from .report import render_html

def _load(p): return Snapshot.from_dict(json.loads(Path(p).read_text()))

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="yumalab", description="Offline Bittensor incentive/consensus lab ($0, no wallet, no network)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("analyze", "scenario"):
        s = sub.add_parser(name); s.add_argument("snapshot")
        s.add_argument("--kappa", type=float, default=0.5)
        s.add_argument("--threshold", type=float, default=0.98)
        s.add_argument("--out", help="write HTML report here")
        s.add_argument("--json-out", help="write JSON analysis here")
        if name == "scenario":
            s.add_argument("--name", choices=["honest","copycat","collusion","whale"], required=True)
    a = ap.parse_args(argv)
    snap = _load(a.snapshot)
    if a.cmd == "scenario":
        snap = scenario(a.name, snap)
    result = analyze(snap, kappa=a.kappa, threshold=a.threshold)
    if a.cmd == "scenario": result["scenario"] = a.name
    print(json.dumps(result, indent=2))
    if a.out: Path(a.out).write_text(render_html(result, f"YumaLab — subnet {result['netuid']}"))
    if a.json_out: Path(a.json_out).write_text(json.dumps(result, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
