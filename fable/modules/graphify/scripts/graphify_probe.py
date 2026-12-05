#!/usr/bin/env python3
"""FABLE-internal Graphify probe (stdlib only)."""
import argparse, json, os, subprocess, sys
from pathlib import Path

def find_engine(explicit=None):
    if explicit:
        p = Path(explicit).resolve()
        return str(p) if (p / "__main__.py").exists() else None
    script = Path(__file__).resolve()
    fable_root = script.parents[3]  # modules/graphify/scripts/probe.py -> fable root
    candidates = [
        os.environ.get("GRAPHIFY_ENGINE"),
        str(fable_root / "modules/graphify/engine/graphify"),
        str(fable_root / "modules/graphify/engine"),
    ]
    for v in candidates:
        if not v: continue
        p = Path(v).resolve()
        if (p / "__main__.py").exists(): return str(p)
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--engine", default=None)
    ap.add_argument("--python", dest="python", default=os.environ.get("GRAPHIFY_PYTHON") or sys.executable)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    graph = root / "graphify-out" / "graph.json"
    engine = find_engine(args.engine)
    result = {"root": str(root), "graph_exists": graph.exists(), "graph_path": str(graph), "engine": engine}
    env = os.environ.copy()
    if engine:
        env["PYTHONPATH"] = str(Path(engine).parent) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    cmd = [args.python, "-c", "import graphify, os; print(graphify.__file__)"]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=20, env=env)
        result["graphify_import"] = p.returncode == 0
        result["graphify_file"] = (p.stdout or "").strip() or None
        if p.returncode != 0: result["graphify_import_error"] = (p.stderr or p.stdout).strip()[-500:]
    except Exception as e:
        result["graphify_import"] = False; result["graphify_import_error"] = str(e)
    cmd = [args.python, "-m", "graphify", "--help"]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=20, env=env)
        result["cli_ok"] = p.returncode == 0
        result["cli_head"] = (p.stdout or p.stderr).splitlines()[:3]
        result["cli_exit"] = p.returncode
    except Exception as e:
        result["cli_ok"] = False; result["cli_error"] = str(e)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("cli_ok") else 1

if __name__ == "__main__":
    raise SystemExit(main())
