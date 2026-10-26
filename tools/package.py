"""Run the official static checker, then build dist/<skill>.zip for Devpost.

Usage:  python tools/package.py [skill-name]
The ZIP contains only the skill folder (SKILL.md + references/*.md), uses
forward slashes, and is refused if it exceeds the 10 MB contest limit.
"""
import json
import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.environ.get("KIT", os.path.expanduser("~/.claude/skills/uliya-skill-kit"))
SKILL = sys.argv[1] if len(sys.argv) > 1 else "homeproof"
SKILL_DIR = os.path.join(ROOT, "skill", SKILL)
DIST = os.path.join(ROOT, "dist")
MAX_BYTES = 10 * 1024 * 1024


def check():
    checker = os.path.join(KIT, "scripts", "check-skill.mjs")
    proc = subprocess.run(["node", checker, SKILL_DIR], capture_output=True, text=True, encoding="utf-8")
    if proc.returncode == 2:
        sys.exit("checker error: " + proc.stderr)
    result = json.loads(proc.stdout)
    print("checker status:", result["status"], "| errors:", result["summary"]["errors"], "warnings:", result["summary"]["warnings"])
    for d in result["diagnostics"]:
        print(f"  [{d['severity']}] {d['code']} {d.get('file','')}:{d.get('line','')} {d['message']}")
    if result["summary"]["errors"]:
        sys.exit("not uploadable: fix the errors above")


def package():
    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, SKILL + ".zip")
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for folder, _dirs, files in os.walk(SKILL_DIR):
            for name in sorted(files):
                if not name.endswith(".md"):
                    sys.exit(f"refusing to package non-Markdown file: {name}")
                full = os.path.join(folder, name)
                arc = os.path.relpath(full, os.path.dirname(SKILL_DIR)).replace(os.sep, "/")
                zf.write(full, arc)
                print("  added", arc)
    size = os.path.getsize(out)
    if size > MAX_BYTES:
        sys.exit(f"ZIP is {size} bytes, over the 10 MB limit")
    print("wrote", out, f"({size} bytes)")


if __name__ == "__main__":
    check()
    package()
