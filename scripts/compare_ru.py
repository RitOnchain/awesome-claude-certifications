#!/usr/bin/env python3
"""Compare translated Russian markdown files in ru/ against their English originals."""
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUFFIX = "%20Please%20answer%20in%20Russian."
ASK_RE = re.compile(r"https://claude\.ai/new\?q=[^)\s]+")
MAX_ASK_LEN = 4000

CUSTOM_QUIZ_URLS = {
    ("ru/exams/architect-foundations.md", 36): "https://claude.ai/new?q="
    + urllib.parse.quote(
        "I'm preparing for the Claude Certified Architect - Foundations (CCAR-F) exam. "
        "Quiz me on all five domains in proportion to their weights: "
        "Agentic Architecture & Orchestration (27%), "
        "Tool Design & MCP Integration (18%), "
        "Claude Code Configuration & Workflows (20%), "
        "Prompt Engineering & Structured Output (20%), "
        "Context Management & Reliability (15%). "
        "Ask one scenario-based multiple-choice question at a time in the style of the real exam, "
        "wait for my answer, then explain why each option is right or wrong in simple words. "
        "Keep score and focus on my weak spots. Please answer in Russian.",
        safe="",
    ),
    ("ru/exams/developer-foundations.md", 34): "https://claude.ai/new?q="
    + urllib.parse.quote(
        "I'm preparing for the Claude Certified Developer - Foundations (CCDV-F) exam. "
        "Quiz me on all eight domains in proportion to their weights: "
        "Agents and Workflows (17%), "
        "Applications and Integration (20%), "
        "Claude Code (8%), "
        "Eval, Testing, and Debugging (10%), "
        "Model Selection and Optimization (12%), "
        "Prompt and Context Engineering (15%), "
        "Security and Safety (8%), "
        "Tools and MCP (10%). "
        "Ask one scenario-based multiple-choice question at a time in the style of the real exam, "
        "wait for my answer, then explain why each option is right or wrong in simple words. "
        "Keep score and focus on my weak spots. Please answer in Russian.",
        safe="",
    ),
    ("ru/exams/associate-foundations.md", 34): "https://claude.ai/new?q="
    + urllib.parse.quote(
        "I'm preparing for the Claude Certified Associate - Foundations (CCAO-F) exam. "
        "Quiz me on all six domains in proportion to their weights: "
        "Task Definition and Prompting (15%), "
        "Output Evaluation and Quality Control (20%), "
        "Capability, Model, and Context Selection (15%), "
        "Workflow Design and Integration (18%), "
        "Configuration and Knowledge Management (15%), "
        "Responsible Use, Data Protection, and Governance (17%). "
        "Ask one scenario-based multiple-choice question at a time in the style of the real exam, "
        "wait for my answer, then explain why each option is right or wrong in simple words. "
        "Keep score and focus on my weak spots. Please answer in Russian.",
        safe="",
    ),
    ("ru/exams/developer-professional.md", 12): "https://claude.ai/new?q="
    + urllib.parse.quote(
        "I'm preparing for the Claude Certified Developer - Professional (CCDV-P) exam. "
        "Quiz me on all eight domains in proportion to their weights: "
        "Advanced Agent Architecture and Orchestration (17%), "
        "Production Integration, Reliability, and Knowledge Grounding (20%), "
        "Observability and Production Monitoring (12%), "
        "Advanced Debugging and Incident Response (10%), "
        "Evaluation Engineering and Quality Assurance (12%), "
        "Cost and Latency Optimization at Scale (8%), "
        "Runtime Guardrails and Production Security (11%), "
        "Agent Fleet Operations for Software Delivery (10%). "
        "Ask one scenario-based multiple-choice question at a time in the style of the real exam, "
        "wait for my answer, then explain why each option is right or wrong in simple words. "
        "Keep score and focus on my weak spots. Please answer in Russian.",
        safe="",
    ),
    ("ru/exams/architect-professional.md", 12): "https://claude.ai/new?q="
    + urllib.parse.quote(
        "I'm preparing for the Claude Certified Architect - Professional (CCAR-P) exam. "
        "Quiz me on all seven domains in proportion to their weights: "
        "Solution Design and Architecture (18%), "
        "Claude Models, Prompting, and Context Engineering (13%), "
        "Integration (21%), "
        "Evaluation, Testing, and Optimization (17%), "
        "Governance, Safety, and Risk Management (16%), "
        "Stakeholder Communication and Lifecycle Management (7%), "
        "Developer Productivity and Operational Enablement (8%). "
        "Ask one scenario-based multiple-choice question at a time in the style of the real exam, "
        "wait for my answer, then explain why each option is right or wrong in simple words. "
        "Keep score and focus on my weak spots. Please answer in Russian.",
        safe="",
    ),
}

errors = []
ru_files = sorted(
    f
    for f in (ROOT / "ru").rglob("*.md")
    if f.relative_to(ROOT).as_posix() not in ("ru/TERMS.md", "ru/UPSTREAM-ISSUES.md")
)

for ru_file in ru_files:
    ru_rel = ru_file.relative_to(ROOT).as_posix()
    orig_rel = ru_file.relative_to(ROOT / "ru").as_posix()
    orig_file = ROOT / orig_rel
    if not orig_file.exists():
        errors.append(f"{ru_rel}: missing original {orig_rel}")
        continue

    orig_t = orig_file.read_text(encoding="utf-8")
    ru_t = ru_file.read_text(encoding="utf-8")

    metrics = {
        "headings": (
            len(re.findall(r"^#+ ", orig_t, re.M)),
            len(re.findall(r"^#+ ", ru_t, re.M)),
        ),
        "table_lines": (
            len(re.findall(r"^\|", orig_t, re.M)),
            len(re.findall(r"^\|", ru_t, re.M)),
        ),
        "questions": (
            len(re.findall(r"^\*\*Q\d+\.\*\*", orig_t, re.M)),
            len(re.findall(r"^\*\*Q\d+\.\*\*", ru_t, re.M)),
        ),
        "details_open": (orig_t.count("<details>"), ru_t.count("<details>")),
        "details_close": (orig_t.count("</details>"), ru_t.count("</details>")),
        "img_tags": (orig_t.count("<img"), ru_t.count("<img")),
        "srcset_attrs": (orig_t.count("srcset="), ru_t.count("srcset=")),
    }

    orig_asks = ASK_RE.findall(orig_t)
    ru_asks = ASK_RE.findall(ru_t)
    metrics["ask_claude"] = (len(orig_asks), len(ru_asks))
    max_len = max((len(u) for u in ru_asks), default=0)

    print(f"=== {orig_rel} vs {ru_rel} ===")
    for k, (ov, rv) in metrics.items():
        status = "OK" if ov == rv else "MISMATCH"
        print(f"  {k}: orig={ov}, ru={rv} [{status}]")
        if ov != rv:
            errors.append(f"{ru_rel}: {k} mismatch ({ov} != {rv})")
    print(f"  max_ask_claude_len: {max_len} (limit {MAX_ASK_LEN})")

    for i, (ou, ru_u) in enumerate(zip(orig_asks, ru_asks), 1):
        if len(ru_u) > MAX_ASK_LEN:
            errors.append(f"{ru_rel}: Ask Claude #{i} exceeds {MAX_ASK_LEN} chars ({len(ru_u)})")
        expected = CUSTOM_QUIZ_URLS.get((ru_rel, i))
        if expected is not None:
            if ru_u != expected:
                errors.append(f"{ru_rel}: Ask Claude #{i} does not match expected Quiz me on this exam URL")
            continue
        if ru_u != ou + SUFFIX:
            errors.append(f"{ru_rel}: Ask Claude #{i} URL mismatch")

    nq = metrics["questions"][0]
    if nq > 0:
        orig_ans = re.findall(r"^\*\*Answer:\s*([A-D])\.\*\*", orig_t, re.M)
        ru_ans = re.findall(r"^\*\*Ответ:\s*([A-D])\.\*\*", ru_t, re.M)
        print(f"  answer_letters: orig={len(orig_ans)}, ru={len(ru_ans)}, equal={orig_ans == ru_ans}")
        if orig_ans != ru_ans or len(orig_ans) != nq:
            errors.append(f"{ru_rel}: answer letters mismatch")

        q_block_re = re.compile(r"^(\*\*Q\d+\.\*\*[^\n]+\n\n(?:- \*\*[A-D]\.\*\*[^\n]+\n)+)", re.M)
        orig_qs = q_block_re.findall(orig_t)
        ru_qs = q_block_re.findall(ru_t)
        print(f"  verbatim_q_blocks: orig={len(orig_qs)}, ru={len(ru_qs)}, equal={orig_qs == ru_qs}")
        if len(orig_qs) != nq or orig_qs != ru_qs:
            for idx, (oq, rq) in enumerate(zip(orig_qs, ru_qs), 1):
                if oq != rq:
                    errors.append(f"{ru_rel}: Q{idx} text/options differ from original")
            if len(orig_qs) != len(ru_qs):
                errors.append(f"{ru_rel}: question block count differs ({len(orig_qs)} != {len(ru_qs)})")

    if re.search(r"\bкейс\w*", ru_t, re.I):
        errors.append(f"{ru_rel}: contains forbidden word 'кейс'")

if errors:
    print("\nERRORS:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nALL CHECKS PASSED!")
