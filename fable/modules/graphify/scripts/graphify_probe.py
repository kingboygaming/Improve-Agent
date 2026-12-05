#!/usr/bin/env python3
"""FABLE-internal Graphify probe (stdlib only)."""
import argparse, json, os, subprocess, sys
from pathlib import Path

CRITICAL_IMPORTS = [
    ("networkx", "networkx"),
    ("numpy", "numpy"),
    ("rapidfuzz", "rapidfuzz"),
    ("yaml", "pyyaml"),
    ("tree_sitter", "tree-sitter"),
]

def find_engine(explicit=None):
    if explicit:
        p = Path(explicit).resolve()
        return str(p) if (p / "__main__.py").exists() else None
    script = Path(__file__).resolve()
    fable_root = script.parents[3]  # .../fable/modules/graphify/scripts/probe.py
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

def default_python():
    if os.environ.get("GRAPHIFY_PYTHON"):
        return os.environ["GRAPHIFY_PYTHON"]
    script = Path(__file__).resolve()
    fable_root = script.parents[3]
    local = fable_root / "modules/graphify/.venv/Scripts/python.exe"
    if local.exists():
        return str(local)
    return sys.executable

def run(cmd, env, timeout=30):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--engine", default=None)
    ap.add_argument("--python", dest="python", default=None)
    args = ap.parse_args()
    py = args.python or default_python()
    root = Path(args.root).resolve()
    graph = root / "graphify-out" / "graph.json"
    engine = find_engine(args.engine)
    result = {
        "root": str(root),
        "graph_exists": graph.exists(),
        "graph_path": str(graph),
        "engine": engine,
        "python": py,
        "python_exists": Path(py).exists() or os.path.basename(py) == py,
    }
    env = os.environ.copy()
    if engine:
        env["PYTHONPATH"] = str(Path(engine).parent) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    # import graphify
    try:
        p = run([py, "-c", "import graphify, os; print(graphify.__file__)"], env)
        result["graphify_import"] = p.returncode == 0
        result["graphify_file"] = (p.stdout or "").strip() or None
        if p.returncode != 0:
            result["graphify_import_error"] = (p.stderr or p.stdout).strip()[-800:]
    except Exception as e:
        result["graphify_import"] = False; result["graphify_import_error"] = str(e)
    # cli
    try:
        p = run([py, "-m", "graphify", "--help"], env)
        result["cli_ok"] = p.returncode == 0
        result["cli_head"] = (p.stdout or p.stderr).splitlines()[:3]
        result["cli_exit"] = p.returncode
    except Exception as e:
        result["cli_ok"] = False; result["cli_error"] = str(e)
    # critical deps
    missing = []
    dep_details = {}
    for mod, pkg in CRITICAL_IMPORTS:
        try:
            p = run([py, "-c", f"import {mod}; print(getattr({mod}, '__version__', 'ok'))"], env, timeout=20)
            ok = p.returncode == 0
            dep_details[pkg] = {"ok": ok, "version": (p.stdout or "").strip() if ok else None}
            if not ok:
                missing.append(pkg)
                dep_details[pkg]["error"] = (p.stderr or p.stdout).strip()[-300:]
        except Exception as e:
            missing.append(pkg)
            dep_details[pkg] = {"ok": False, "error": str(e)}
    result["deps_ok"] = len(missing) == 0
    result["missing_deps"] = missing
    result["deps"] = dep_details
    result["ready"] = bool(result.get("graphify_import") and result.get("cli_ok") and result.get("deps_ok") and engine)
    if not result["ready"]:
        reasons = []
        if not engine: reasons.append("engine not found")
        if not result.get("graphify_import"): reasons.append("graphify import failed")
        if not result.get("cli_ok"): reasons.append("graphify cli failed")
        if missing: reasons.append("missing deps: " + ", ".join(missing))
        result["not_ready_reason"] = "; ".join(reasons)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ready"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
