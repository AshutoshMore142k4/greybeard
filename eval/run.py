"""Run each task headless with and without a skill, grade with hidden tests.

usage: python eval/run.py OUT.jsonl MODEL REPS cond=path|none [cond=path|none ...]
Needs the `claude` CLI. Each run gets a fresh copy of the task in a temp folder.
"""
import difflib
import os
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

TASKS = Path(__file__).parent / "tasks"
SKIP = {"PROMPT.txt", "hidden_test.py"}


def read(p):
    return p.read_text(encoding="utf-8").splitlines()


def changed_lines(orig, new):
    """Lines added or removed across source files, ignoring blank lines."""
    n = 0
    for f in set(p.name for p in list(orig.glob("*.py")) + list(new.glob("*.py"))):
        if f.startswith("test_") or f == "hidden_test.py":
            continue
        a = read(orig / f) if (orig / f).exists() else []
        b = read(new / f) if (new / f).exists() else []
        for d in difflib.unified_diff(a, b, lineterm="", n=0):
            if d[:1] in "+-" and d[:3] not in ("+++", "---") and d[1:].strip():
                n += 1
    return n


def tests_added(orig, new):
    def count(d):
        return sum(p.read_text(encoding="utf-8").count("def test_") for p in d.glob("test_*.py"))
    return count(new) - count(orig)


def run_one(task, cond, skill, model):
    src = TASKS / task
    work = Path(tempfile.mkdtemp(prefix=f"{task}_{cond}_"))
    for p in src.iterdir():
        if p.name not in SKIP:
            shutil.copy(p, work / p.name)
    cmd = [
        shutil.which("claude"), "-p", (src / "PROMPT.txt").read_text(encoding="utf-8").strip(),
        "--model", model, "--output-format", "json", "--permission-mode", "acceptEdits",
        "--allowedTools", "Read", "Edit", "Write", "Bash(python:*)",
        "--setting-sources", "project", "--disable-slash-commands",
        "--no-session-persistence", "--max-budget-usd", "1.0",
    ]
    if skill:
        cmd += ["--append-system-prompt-file", str(skill)]
    t = time.time()
    proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, encoding="utf-8", timeout=600)
    secs = round(time.time() - t, 1)
    try:
        out = json.loads(proc.stdout)
    except Exception:
        out = {"error": (proc.stdout + proc.stderr)[-300:]}
    shutil.copy(src / "hidden_test.py", work / "hidden_test.py")
    g = subprocess.run([sys.executable, "-m", "unittest", "hidden_test"], cwd=work, capture_output=True, text=True)
    return {
        "task": task, "cond": cond, "pass": g.returncode == 0,
        "changed_lines": changed_lines(src, work), "tests_added": tests_added(src, work),
        "cost": round(out.get("total_cost_usd", 0), 3), "turns": out.get("num_turns"),
        "secs": secs, "error": out.get("error"), "dir": str(work),
    }


def main():
    out_path, model, reps, *conds = sys.argv[1:]
    conds = [c.split("=", 1) for c in conds]
    for rep in range(int(reps)):
        for task in sorted(p.name for p in TASKS.iterdir() if not os.environ.get('ONLY') or p.name in os.environ['ONLY'].split(',')):
            for cond, path in conds:
                r = run_one(task, cond, None if path == "none" else path, model)
                r["rep"] = rep
                print(json.dumps(r), flush=True)
                with open(out_path, "a", encoding="utf-8") as f:
                    f.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
