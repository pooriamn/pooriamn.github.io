"""Take the figures of the website from the public toolkit studies, so that nothing is typed by hand.   python data/export.py <path to electrochem-toolkit>"""
import csv, json, math, sys
from pathlib import Path
import numpy as np
from electrochem_toolkit import kinetics as k

kit, here = Path(sys.argv[1]), Path(__file__).parent
load = lambda s: json.loads((kit / "studies" / s / "summary.json").read_text("utf-8"))
sys.path.insert(0, str(kit / "studies" / "tafel-analysis"))
import run as study
E, j, _ = k.sweep(study.EL, seed=1)
keep = (j < -2e-6)
rows = [[round(-float(e) * 1e3, 1), float(f"{-float(c) * 1e3:.5g}")] for e, c in zip(E[keep], j[keep])]
t = load("tafel-analysis")
tafel = {"true_slope": round(t["truth"]["slope_mV"], 1), "ru": t["truth"]["Ru_ohm_cm2"], "columns": ["-eta / mV", "-j / mA cm-2"], "sweep": rows,
         "methods": [[m, round(v["slope_mV"], 1), v["r_squared"] and round(v["r_squared"], 4)] for m, v in t["estimates"].items()]}
c = load("corrosion")
corrosion = {"cases": {n: c[n]["description"] for n in c}, "true": {n: round(c[n]["true"]["icorr_uA_cm2"], 1) for n in c}, "ratio": {n: {m: round(v, 2) for m, v in c[n]["ratio_to_true"].items()} for n in c}}
with open(kit / "studies/flow-battery/flow_sweep.csv", newline="") as f: sweep = [[round(float(r["flow_mL_min"]), 1), round(100 * float(r["energy_efficiency"]), 2), round(float(r["net_energy_Wh"]), 3)] for r in csv.DictReader(f)]
b = load("flow-battery")
flow = {"columns": ["flow / mL min-1", "stack energy efficiency / %", "net energy per cycle / Wh"], "sweep": sweep, "best": round(b["best_net_energy_flow_mL_min"], 1),
        "fade": {n: {q: round(b[n][q], 2) for q in ("cycle1_Ah", "cycle80_Ah", "after_remix_Ah")} for n in b if n.startswith("crossover")}}
(here / "figures.json").write_text(json.dumps({"source": "electrochem-toolkit 0.5.0, doi:10.5281/zenodo.24407002", "tafel": tafel, "corrosion": corrosion, "flow": flow}, separators=(",", ":")) + "\n", "utf-8")
print(len(rows), len(sweep), corrosion["ratio"], flow["best"], flow["fade"])
