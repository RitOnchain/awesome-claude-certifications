#!/usr/bin/env python3
"""Check internal links, images, anchors and practice-question blocks in every markdown page."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors, nq = [], 0

def anchors(f):
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-") for h in re.findall(r"^#+ (.+)$", f.read_text(encoding="utf-8"), re.M)}

for f in sorted(ROOT.rglob("*.md")):
    rel = f.relative_to(ROOT)
    if ".git" in f.parts or ".github" in f.parts or f.name in ("CLAUDE.md", "CONTRIBUTING.md") or rel.as_posix() in ("ru/TERMS.md", "ru/UPSTREAM-ISSUES.md"):
        continue
    t = f.read_text(encoding="utf-8")
    body = re.sub(r"```.*?```", "", t, flags=re.S)
    for l in re.findall(r"\]\(([^)\s]+)\)", body) + re.findall(r'(?:src|srcset|href)="([^"]+)"', body):
        if l.startswith(("http", "mailto")):
            continue
        p, _, a = l.partition("#")
        target = (f.parent / p) if p else f
        if not target.exists():
            errors.append(f"{rel}: missing {l}")
        elif a and target.suffix == ".md" and a not in anchors(target):
            errors.append(f"{rel}: missing anchor {l}")
    qs = re.findall(r"^\*\*Q\d+\.\*\*", t, re.M)
    nq += len(qs)
    is_ru = rel.parts[0] == "ru"
    summary_tag = "<details><summary><b>Показать ответ</b></summary>" if is_ru else "<details><summary><b>Show answer</b></summary>"
    if len(qs) != t.count(summary_tag) or t.count("<details>") != t.count("</details>"):
        errors.append(f"{rel}: question/answer blocks do not match")
    if (is_ru and "неофициальный" not in t.lower()) or (not is_ru and "nofficial" not in t):
        errors.append(f"{rel}: missing the unofficial notice")
if errors:
    print(*errors, sep="\n"); sys.exit(f"{len(errors)} problem(s)")
print(f"OK: links, images and {nq} practice questions")
