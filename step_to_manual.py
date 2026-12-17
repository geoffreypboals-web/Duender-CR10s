#!/usr/bin/env python3
"""Generic STEP assembly -> Markdown build manual (standard library only).

    python3 step_to_manual.py ASSEMBLY.step [--example EXAMPLE.md] [-o OUT.md]

The assembly tree is read from the standard AP203/AP214/AP242 product-structure
entities (PRODUCT, PRODUCT_DEFINITION_FORMATION, PRODUCT_DEFINITION,
NEXT_ASSEMBLY_USAGE_OCCURRENCE), so no part names are hard-coded. Each
sub-assembly becomes one step, built from the bottom up.

The optional example manual (Markdown only) supplies the layout: heading
levels, whether steps are titled "Step N", and the bullet character.
Without one, a plain default style is used.
"""
import argparse
import re
import sys
from collections import Counter

DEFAULT_STYLE = {"title_level": 1, "step_level": 2, "step_prefix": True, "bullet": "-"}


def split_args(s):
    """Split a STEP argument list at top-level commas (quotes and parens aware)."""
    out, cur, depth, quoted = [], [], 0, False
    for ch in s:
        if ch == "'":
            quoted = not quoted  # '' escapes toggle twice, which is fine here
        elif not quoted:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == "," and depth == 0:
                out.append("".join(cur).strip())
                cur = []
                continue
        cur.append(ch)
    out.append("".join(cur).strip())
    return out


def unquote(s):
    s = s.strip()
    return s[1:-1].replace("''", "'") if len(s) >= 2 and s[0] == s[-1] == "'" else s


def parse_step(text):
    """Return (entities, ) as {id: (TYPE, [args])}."""
    m = re.search(r"\bDATA\s*;(.*?)\bENDSEC\s*;", text, re.S)
    body = m.group(1) if m else text
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    ents = {}
    for stmt in body.split(";"):
        m = re.match(r"\s*#(\d+)\s*=\s*([A-Za-z_0-9]+)\s*\((.*)\)\s*$", stmt, re.S)
        if m:
            ents[m.group(1)] = (m.group(2).upper(), split_args(m.group(3)))
    return ents


def ref(s):
    return s.strip().lstrip("#")


def build_tree(ents):
    """Return (names, children, roots): children[pd] = Counter of child pd ids."""
    names = {}
    for pid, (typ, a) in ents.items():
        if typ != "PRODUCT_DEFINITION" or len(a) < 3:
            continue
        form = ents.get(ref(a[2]))
        prod = ents.get(ref(form[1][2])) if form and len(form[1]) > 2 else None
        label = ""
        if prod and prod[0] == "PRODUCT" and len(prod[1]) > 1:
            label = unquote(prod[1][1]) or unquote(prod[1][0])
        names[pid] = label or f"Part #{pid}"
    children = {}
    for typ, a in ents.values():
        if typ == "NEXT_ASSEMBLY_USAGE_OCCURRENCE" and len(a) >= 5:
            parent, child = ref(a[3]), ref(a[4])
            if parent in names and child in names:
                children.setdefault(parent, Counter())[child] += 1
    used = {c for cs in children.values() for c in cs}
    roots = [p for p in children if p not in used]
    return names, children, roots


def read_style(md):
    """Derive layout from an example Markdown manual."""
    style = dict(DEFAULT_STYLE)
    heads = re.findall(r"^(#{1,6})\s+(.*)$", md, re.M)
    if heads:
        style["title_level"] = len(heads[0][0])
        rest = [h for h in heads[1:] if len(h[0]) > style["title_level"]]
        if rest:
            style["step_level"] = Counter(len(h[0]) for h in rest).most_common(1)[0][0]
            steps = [h for h in rest if len(h[0]) == style["step_level"]]
            style["step_prefix"] = any(re.match(r"step\s*\d+", h[1], re.I) for h in steps)
    b = re.search(r"^\s*([-*+])\s+\S", md, re.M)
    if b:
        style["bullet"] = b.group(1)
    return style


def render(names, children, roots, style, title):
    h = lambda lvl, t: "#" * lvl + " " + t
    lines = [h(style["title_level"], title), ""]
    n = 0
    seen = set()

    def visit(pd):
        nonlocal n
        if pd in seen or pd not in children:
            return
        seen.add(pd)
        for c in children[pd]:
            visit(c)
        n += 1
        head = f"Step {n}: Build {names[pd]}" if style["step_prefix"] else f"Build {names[pd]}"
        lines.extend([h(style["step_level"], head), ""])
        for c, qty in sorted(children[pd].items(), key=lambda kv: names[kv[0]]):
            lines.append(f"{style['bullet']} {qty} x {names[c]}")
        lines.append("")

    for r in roots:
        visit(r)
    if n == 0:
        lines.extend(["No assembly structure found in the STEP file.", ""])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("step")
    ap.add_argument("--example", help="example manual (Markdown) to follow")
    ap.add_argument("-o", "--output", help="output file (default: stdout)")
    args = ap.parse_args(argv)
    with open(args.step, encoding="utf-8", errors="replace") as f:
        ents = parse_step(f.read())
    style = dict(DEFAULT_STYLE)
    if args.example:
        with open(args.example, encoding="utf-8") as f:
            style = read_style(f.read())
    names, children, roots = build_tree(ents)
    title = names[roots[0]] + " build manual" if roots else "Build manual"
    out = render(names, children, roots, style, title)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out)
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
