"""Fail if this public repo holds internal host names, drive paths or private-repo links (INF-01).

Run from the repo root:  python3 check_public.py
"""
import re, subprocess, sys
from pathlib import Path

PATTERNS = [
    r"\blambda0?2\b", r"mastercomputer", r"tail40d10c", r"\b[A-Z]:\\", r"Windows D:",
    r"github\.com/geoffreypboals-web/(?!Duender-CR10s)",
]
TEXT = {".md", ".py", ".json", ".txt", ".yml", ".yaml", ".toml"}


def main():
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split()
    bad = []
    for name in files:
        p = Path(name)
        if p.suffix.lower() not in TEXT or name == "check_public.py":
            continue
        for n, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
            for pat in PATTERNS:
                if re.search(pat, line, re.IGNORECASE):
                    bad.append(f"{name}:{n}: {pat}")
    if not Path("LICENSE").exists():
        bad.append("LICENSE missing")
    print("\n".join(bad) or "clean")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
