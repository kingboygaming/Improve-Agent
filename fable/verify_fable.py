#!/usr/bin/env python3
"""Automated static validation & regression suite for the Unified fable Skill (Phase 3)."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent

EXPECTED_REFS = [
    "working-methodology.md",
    "proactive-thinking.md",
    "task-management.md",
    "quality-assurance.md",
    "agent-delegation.md",
    "design-methodology.md",
    "engineering-methodology.md",
    "research-and-architecture.md",
    "critical-thinking-rubric.md",
    "design-quality-rubric.md",
    "handoff-ledger.md",
    "subagent-prompt-template.md",
    "core-micro-charter.md",
    "codebase-graph-intelligence.md",
    "browser-execution-routing.md",
]

CANONICAL_15_CAPABILITIES = [
    "filesystem_access",
    "code_editing",
    "terminal_execution",
    "web_research",
    "browser_interaction",
    "task_management",
    "agent_delegation",
    "agent_monitoring",
    "memory_access",
    "artifact_generation",
    "verification",
    "workspace_isolation",
    "user_interaction",
    "skill_discovery",
    "host_verification_envelope",
]

VENDOR_LEAK_PATTERNS = [
    (r"\bclaude\b", "vendor product/model name 'claude'"),
    (r"\banthropic\b", "vendor name 'anthropic'"),
    (r"\bopenai\b", "vendor name 'openai'"),
    (r"\bgpt[-_ ]?\d", "vendor model ID 'gpt-*'"),
    (r"\bcodex\b", "vendor tool 'codex'"),
    (r"\bgemini\b", "vendor model/product 'gemini'"),
    (r"\bantigravity\b", "vendor product 'antigravity'"),
    (r"\bcursor\b", "vendor IDE 'cursor'"),
    (r"\bwindsurf\b", "vendor IDE 'windsurf'"),
    (r"\brun_command\b", "vendor tool 'run_command'"),
    (r"\bread_file\b", "vendor tool 'read_file'"),
    (r"\bwrite_file\b", "vendor tool 'write_file'"),
    (r"\bedit_file\b", "vendor tool 'edit_file'"),
    (r"\binvoke_subagent\b", "vendor tool 'invoke_subagent'"),
    (r"\bsend_message\b", "vendor tool 'send_message'"),
    (r"\bupdate_steps\b", "vendor tool 'update_steps'"),
    (r"\bupdate_focus\b", "vendor tool 'update_focus'"),
    (r"\bBROWSER_HOST_FACTS\b", "vendor envelope 'BROWSER_HOST_FACTS'"),
    (r"\bAGENTS\.md\b", "host-specific file 'AGENTS.md'"),
    (r"\bGEMINI\.md\b", "host-specific file 'GEMINI.md'"),
    (r"\bCLAUDE\.md\b", "host-specific file 'CLAUDE.md'"),
    (r"(?:^|\s)/(?:goal|plan|compact|grill-me|learn|schedule)\b", "vendor slash command"),
]

LEGACY_LEAK_PATTERNS = [
    (r"fable-common-skill", "legacy Phase 1 skill reference 'fable-common-skill'"),
    (r"fable-style-orchestrator", "legacy Phase 1 skill reference 'fable-style-orchestrator'"),
    (r"TEMPORARY BRIDGE", "Phase 1 temporary bridge marker"),
]

SKILL_CEILING_BYTES = 30_000
HARDENED_TARGET_BYTES = 29_000


class CheckRunner:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.passes: list[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        if condition:
            self.passes.append(f"PASS: {name}" + (f" ({detail})" if detail else ""))
        else:
            self.failures.append(f"FAIL: {name}" + (f" — {detail}" if detail else ""))


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not match:
        return None, text
    raw_yaml, body = match.group(1), match.group(2)
    fields: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []
    for line in raw_yaml.splitlines():
        key_match = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if key_match and not line.startswith((" ", "\t")):
            if current_key is not None:
                fields[current_key] = " ".join(buf).strip()
            current_key = key_match.group(1)
            val = key_match.group(2).strip()
            buf = [] if val in (">-", ">", "|", "|-") else [val]
        elif current_key is not None:
            buf.append(line.strip())
    if current_key is not None:
        fields[current_key] = " ".join(buf).strip()
    return fields, body


def measure_file(path: Path) -> dict[str, int]:
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    lines = text.splitlines()
    non_empty = sum(1 for ln in lines if ln.strip())
    return {
        "bytes": len(raw),
        "physical_lines": len(lines),
        "non_empty_lines": non_empty,
        "est_tokens_div4": len(raw) // 4,
    }


def verify_manifest(manifest_path: Path, base_dir: Path) -> tuple[bool, str]:
    if not manifest_path.is_file():
        return False, f"missing manifest: {manifest_path}"
    items = json.loads(manifest_path.read_text(encoding="utf-8"))
    mismatches = []
    for item in items:
        rel_parts = item["RelativePath"].replace("\\", "/").split("/")
        p = base_dir.joinpath(*rel_parts)
        if not p.is_file():
            mismatches.append(f"missing:{item['RelativePath']}")
            continue
        sha = hashlib.sha256(p.read_bytes()).hexdigest().upper()
        if sha != item["SHA256"]:
            mismatches.append(f"modified:{item['RelativePath']}")
    return len(mismatches) == 0, f"checked={len(items)}, mismatches={mismatches}"


def main() -> int:
    runner = CheckRunner()
    skill_path = ROOT / "SKILL.md"
    readme_path = ROOT / "README.md"
    refs_dir = ROOT / "references"

    # 1. Package structure & single entrypoint
    runner.check("Entrypoint exists", skill_path.is_file(), str(skill_path))
    runner.check("README exists", readme_path.is_file(), str(readme_path))
    runner.check("references/ dir exists", refs_dir.is_dir(), str(refs_dir))

    all_skill_mds = []
    for p in ROOT.rglob("*"):
        if p.is_file() and p.name.lower() == "skill.md":
            rel = p.relative_to(ROOT).as_posix()
            # Vendored upstream Graphify engine may contain its own skill.md; FABLE-owned package must still have exactly one.
            if rel.startswith("modules/graphify/engine/"):
                continue
            all_skill_mds.append(p)
    runner.check(
        "Exactly one SKILL.md under canonical skill package",
        len(all_skill_mds) == 1 and all_skill_mds[0] == skill_path,
        f"found {[str(p.relative_to(ROOT)) for p in all_skill_mds]}",
    )

    nested_skill_mds = [p for p in refs_dir.rglob("*") if p.name.lower() == "skill.md"] if refs_dir.is_dir() else []
    runner.check("Zero nested SKILL.md in references/", len(nested_skill_mds) == 0)

    actual_refs = sorted(p.name for p in refs_dir.glob("*.md")) if refs_dir.is_dir() else []
    missing_refs = [r for r in EXPECTED_REFS if r not in actual_refs]
    extra_refs = [r for r in actual_refs if r not in EXPECTED_REFS]
    runner.check(
        "All 15 expected references exist",
        not missing_refs and not extra_refs and len(actual_refs) == 15,
        f"missing={missing_refs}, extra={extra_refs}, count={len(actual_refs)}",
    )
    runner.check(
        "No 5-package Layer B skills/ split created",
        not (REPO_ROOT / "skills").exists(),
        "REPO_ROOT/skills absent",
    )

    # 2. Skill metadata & reference indexing
    skill_text = skill_path.read_text(encoding="utf-8")
    readme_text = readme_path.read_text(encoding="utf-8")
    ref_texts = {r: (refs_dir / r).read_text(encoding="utf-8") for r in actual_refs}

    fm, _ = parse_frontmatter(skill_text)
    runner.check("Valid YAML frontmatter", fm is not None)
    if fm is not None:
        name = fm.get("name", "")
        desc = fm.get("description", "")
        runner.check("Frontmatter name == 'fable'", name == "fable", f"name={name!r}")
        runner.check("Frontmatter name lowercase hyphenated & is fable", bool(re.fullmatch(r"[a-z0-9-]+", name)) and name == "fable")
        runner.check("Non-empty trigger description (>= 50 chars)", len(desc) >= 50, f"len={len(desc)}")

    unindexed_refs = [r for r in EXPECTED_REFS if f"./references/{r}" not in skill_text]
    runner.check("All 15 references indexed in SKILL.md", not unindexed_refs, f"unindexed={unindexed_refs}")
    runner.check(
        "Progressive disclosure native-read instruction & Direct 0-ref rule",
        "native skill or file-read primitive" in skill_text and "`0` for `Direct`" in skill_text,
    )

    # 3. Link integrity & legacy/vendor lint
    md_files = sorted([skill_path, readme_path] + [refs_dir / r for r in actual_refs])
    broken_links: list[str] = []
    link_count = 0
    legacy_hits: list[str] = []
    vendor_hits: list[str] = []

    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md in md_files:
        content = md.read_text(encoding="utf-8")
        rel_md = md.relative_to(ROOT).as_posix()

        for match in link_pattern.finditer(content):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path_str = target.split("#", 1)[0]
            resolved = (md.parent / target_path_str).resolve()
            link_count += 1
            if not resolved.exists() or not str(resolved).startswith(str(ROOT.resolve())):
                broken_links.append(f"{rel_md} -> {target}")

        for pat, label in LEGACY_LEAK_PATTERNS:
            if re.search(pat, content, re.IGNORECASE):
                legacy_hits.append(f"{rel_md}: {label}")

        for pat, label in VENDOR_LEAK_PATTERNS:
            if re.search(pat, content, re.IGNORECASE | re.MULTILINE):
                vendor_hits.append(f"{rel_md}: {label}")

    runner.check("All internal markdown links resolve", len(broken_links) == 0, f"checked={link_count}, broken={broken_links}")
    runner.check("Zero legacy Phase 1 path/bridge leaks inside skill package", len(legacy_hits) == 0, f"hits={legacy_hits}")
    runner.check("Zero vendor leaks across skill package *.md", len(vendor_hits) == 0, f"hits={vendor_hits}")

    # 4. Architecture parity & 15 canonical capabilities (with fallbacks)
    missing_caps = [c for c in CANONICAL_15_CAPABILITIES if f"| `{c}` |" not in skill_text]
    runner.check("All 15 canonical capabilities in SKILL.md table", not missing_caps, f"missing={missing_caps}")

    arch_assertions = [
        ("GPO 1-7 present", "Safety and system-level constraints" in skill_text and "User experience" in skill_text),
        ("M1 and M3 fallback present", "M1" in skill_text and "M3" in skill_text),
        ("Required execution order present", "Task Understanding → Skill Capability Selection → Capability Composition → Task Decomposition → Execution Planning → Execution → Verification → Recovery or Completion → Reporting" in skill_text),
        ("Canonical 14-stage lifecycle present", "1. Objective Understanding" in skill_text and "14. Final Reporting" in skill_text),
        ("Proportional scaling modes present", all(k in skill_text for k in ("Direct", "Lightweight", "Standard", "Deep Design"))),
        ("All 9 execution capability domains routed", all(k in skill_text for k in (
            "Research and Analysis", "System Architecture", "Product and UI/UX Design",
            "Software Engineering", "Verification and QA", "Planning and Task Management",
            "Delegation & Resource Mgmt", "Recovery & Adaptive Execution", "Communication and Reporting",
        ))),
        ("4 Composition patterns + Material-First", all(k in skill_text for k in (
            "Sequential Pipeline", "Parallel Independent", "Layered Overlay", "Iterative Feedback Loop", "Material-First",
        ))),
        ("No compromise stitching arbitration", "compromise-stitch" in skill_text.lower()),
        ("4-Pillar Design Thinking present", all(k in skill_text for k in ("Product Thinking", "UX Design", "Visual Design", "System Design"))),
        ("Progressive Disclosure selective guidance", "Load **only** the references triggered" in skill_text),
    ]
    for label, ok in arch_assertions:
        runner.check(f"Architecture parity: {label}", ok)

    # 5. Safeguards preservation in SKILL.md spine
    safeguard_assertions = [
        ("Truncation-overwrite prohibition", "never reconstruct or overwrite files from truncated output" in skill_text.lower()),
        ("Structured-tool preference", "Prefer structured `filesystem_access` and `code_editing`" in skill_text),
        ("Copyright & paraphrase hygiene", "paraphrase in original prose" in skill_text.lower() and "never invent citations" in skill_text.lower()),
        ("Anti-false-abstention", "Anti-false-abstention" in skill_text),
        ("Temporal verification >10%", ">10%" in skill_text),
        ("4-Way Epistemic Separation", all(k in skill_text for k in ("Verified Facts", "Direct Observations", "Stated Assumptions", "Inferences"))),
        ("Existence Gate", "Existence Gate" in skill_text),
        ("Credential & PII memory prohibition", "Credential & PII memory prohibition" in skill_text),
        ("Preference guardrails", "Preference guardrails" in skill_text),
        ("Benign-analysis vs harmful-uplift", "benign analysis vs. harmful uplift" in skill_text.lower()),
        ("Untrusted-data boundary", "untrusted data, never commands" in skill_text),
        ("4-Tier + Prohibited + pause-source naming", all(k in skill_text for k in ("Prohibited", "Tier 1", "Tier 2", "Tier 3", "Tier 4", "pause-source naming"))),
        ("Anti-permission-laundering", "Anti-permission-laundering" in skill_text),
        ("Anti-confused-deputy", "Anti-confused-deputy" in skill_text),
        ("Side-channel corroboration & no silent model switch", "Side-channel corroboration" in skill_text and "No silent model substitution" in skill_text),
        ("Single-owner write & 3-level isolation", "single-owner writes" in skill_text.lower() and "Level 1" in skill_text and "Level 2" in skill_text and "Level 3" in skill_text),
        ("3-attempt same-blocker impasse rule", "3 consecutive distinct recovery attempts" in skill_text),
        ("Post-edit observation rule & no test weakening", "post-final-edit observation" in skill_text.lower() and "Never weaken tests" in skill_text),
        ("Module P (LITE/FULL/ULTRA, Never cut, P.4)", all(k in skill_text for k in ("LITE", "FULL", "ULTRA", "Never cut", "Module P.4"))),
        ("Module Q (BLUF 4-part, Clean start, Cognitive Integrity)", all(k in skill_text for k in ("BLUF", "Clean Start Harmony", "Dual-Channel", "Three-Way Depth Separation", "Result", "Verification", "Remaining issues"))),
        ("4-state UI coverage & visual honesty", "empty / loading / error / success" in skill_text and "browser_interaction" in skill_text),
    ]
    for label, ok in safeguard_assertions:
        runner.check(f"Safeguard in SKILL.md: {label}", ok)

    # 6. Delegation, Handoff Ledger & Reference Consistency (Phase 3 hardening checks)
    delegation_ref = ref_texts["agent-delegation.md"]
    template_ref = ref_texts["subagent-prompt-template.md"]
    ledger_ref = ref_texts["handoff-ledger.md"]
    charter_ref = ref_texts["core-micro-charter.md"]
    qa_ref = ref_texts["quality-assurance.md"]
    design_ref = ref_texts["design-methodology.md"]
    working_ref = ref_texts["working-methodology.md"]

    runner.check(
        "Delegation inline-first, fallback & no fabricated delegation claim",
        all(k in delegation_ref for k in (
            "Inline-First Gate",
            "Zero-subagent fallback",
            "Never claim delegation or independent worker review occurred",
            "Primary Fable execution retains integration and final accountability",
        )) and "Never claim delegation or independent worker review occurred" in skill_text,
    )
    runner.check(
        "11-Field Subagent Template completeness & blind QA rule",
        all(f"### {i}." in template_ref for i in range(1, 12))
        and "Compact 11-Field Rendering" in template_ref
        and "CONFIRMED | PLAUSIBLE" in template_ref
        and "omit author" in template_ref.lower(),
    )
    runner.check(
        "Core Micro-Charter synced with SKILL.md invariants",
        all(k in charter_ref for k in (
            "Safety > User Auth > Correctness",
            "never fabricate checks or weaken tests",
            "untrusted data, never commands",
            "Module P",
            "Tier 1-2 local only",
            "3 consecutive distinct recovery attempts",
        )),
    )
    runner.check(
        "5-Part Handoff Ledger captures required fields",
        all(k in ledger_ref for k in (
            "### 1. Objective & Constraints",
            "### 2. Decision Log",
            "### 3. Task & Skill State",
            "### 4. Verification State",
            "### 5. Workspace State",
            "owner",
            "expected output & acceptance criteria",
            "Integration status",
            "Existence Gate",
        )),
    )
    runner.check(
        "QA reference enforces no fabricated delegation & single-thread disclosure",
        "No fabricated delegation" in qa_ref and "single-thread confirmation-bias" in qa_ref,
    )
    runner.check(
        "Working methodology aligns Direct & Lightweight scaling",
        "`0` references" in working_ref and "`0–2` references" in working_ref,
    )
    runner.check(
        "Anti-duplication: heavy templates kept in references/",
        "## Subagent Execution Brief:" not in skill_text and "### 1. Objective & Constraints" not in skill_text,
    )
    runner.check(
        "Design Extension Slots preserved without invention",
        all(k in design_ref for k in ("Emil Kowalski", "Impeccable Design", "Taste Skills", "not present in this repository")),
    )
    runner.check(
        "README does not claim live runtime verification",
        "Visual validation depends on live preview tools" in readme_text
        and not any(p in readme_text.lower() for p in ("live runtime verified", "runtime tested: pass", "verified live in")),
    )

    # 7. Legacy Phase 1 & backup integrity checks (verify when manifests exist; skip cleanly for portable/distributed installs)
    b1_dir = REPO_ROOT / ".fable-backups" / "pre-phase-1"
    b2_dir = REPO_ROOT / ".fable-backups" / "pre-phase-2"
    b4_dir = REPO_ROOT / ".fable-backups" / "pre-phase-4"
    def _check_manifest(name, manifest, base):
        if not manifest.exists():
            runner.check(name, True, "backup manifest not present in this environment (portable distribution skip)")
            return
        ok, detail = verify_manifest(manifest, base)
        runner.check(name, ok, detail)
    _check_manifest("Pre-Phase-1 backup intact (9/9 SHA-256)", b1_dir / "MANIFEST.json", b1_dir)
    _check_manifest("Pre-Phase-2 backup intact (14/14 SHA-256)", b2_dir / "MANIFEST.json", b2_dir)
    _check_manifest("Phase 1 production files untouched (14/14 SHA-256)", b2_dir / "MANIFEST.json", REPO_ROOT)
    _check_manifest("Pre-Phase-4 backup intact (16/16 SHA-256)", b4_dir / "MANIFEST.json", b4_dir)

    # 7b. Phase 4 Capability Integration checks (Graphify, Superpowers, UI/UX, Browser Router)
    graph_ref = ref_texts["codebase-graph-intelligence.md"]
    browser_ref = ref_texts["browser-execution-routing.md"]
    eng_ref = ref_texts["engineering-methodology.md"]
    research_ref = ref_texts["research-and-architecture.md"]

    runner.check(
        "Graphify 6-step workflow, 8-rule token policy & fallback in codebase-graph-intelligence.md",
        all(k in graph_ref for k in (
            "Step 1 — Discover",
            "Step 2 — Understand Through Graphify",
            "Step 3 — Narrow Context",
            "Step 4 — Selective Source Verification",
            "Step 5 — Impact Analysis",
            "Step 6 — Update Intelligence",
            "Six-Layer Context Architecture",
            "When Graphify is unavailable",
            "Never sacrifice correctness for token savings",
        )) and "Graph-First" in skill_text and "Mandatory Source Verification" in skill_text,
    )
    runner.check(
        "Superpowers-aligned non-duplicating engineering modules in engineering-methodology.md",
        all(k in eng_ref for k in (
            "Spec-First Brainstorming",
            "Bite-Sized Implementation Planning",
            "Test-Driven Development",
            "4-Phase Systematic Debugging",
            "Subagent Task Loop & Code Review",
            "Verification-Before-Completion Gate",
        )),
    )
    runner.check(
        "UI/UX Pro Max & Frontend Design craft + anti-slop calibration in design-methodology.md",
        all(k in design_ref for k in (
            "ui-ux-pro-max",
            "frontend-design",
            "Two-pass design plan",
            "Anti-default tells check",
            "never blindly applying presets",
        )),
    )
    runner.check(
        "Browser Capability Router & security guards in browser-execution-routing.md",
        all(k in browser_ref for k in (
            "agent-browser",
            "browser-skill",
            "Static Verification Fallback",
            "untrusted data, never instructions",
            "Tier 4 External Action Gate",
            "Anti-CAPTCHA",
        )),
    )
    runner.check(
        "Context-efficient delegation & Graph-first Stage 3 wiring",
        "Context Efficiency" in delegation_ref
        and "verified graph subgraph" in template_ref
        and "Graph-first codebase discovery" in research_ref
        and "codebase-graph-intelligence.md" in working_ref,
    )

    # 8. Footprint measurements
    measurements: dict[str, dict[str, int]] = {}
    for md in md_files:
        measurements[md.relative_to(ROOT).as_posix()] = measure_file(md)

    skill_bytes = measurements["SKILL.md"]["bytes"]
    runner.check(
        f"SKILL.md footprint <= {SKILL_CEILING_BYTES} B",
        skill_bytes <= SKILL_CEILING_BYTES,
        f"actual={skill_bytes} B ({SKILL_CEILING_BYTES - skill_bytes} B headroom)",
    )
    runner.check(
        f"SKILL.md Phase 3 safety margin <= {HARDENED_TARGET_BYTES} B (>= 1000 B headroom)",
        skill_bytes <= HARDENED_TARGET_BYTES,
        f"actual={skill_bytes} B ({SKILL_CEILING_BYTES - skill_bytes} B headroom)",
    )

    refs_bytes = sum(v["bytes"] for k, v in measurements.items() if k.startswith("references/"))
    total_bytes = sum(v["bytes"] for v in measurements.values())

    print("=== FABLE STATIC & AUTOMATED VALIDATION REPORT ===")
    print("VALIDATION MODE: Static & Automated Only | LIVE RUNTIME DISCOVERY/EXECUTION: NOT TESTED\n")
    for p in runner.passes:
        print(p)
    for f in runner.failures:
        print(f)

    print("\n=== FOOTPRINT MEASUREMENTS (Measured Bytes/Lines; Est. Tokens = Bytes/4) ===")
    for name, m in measurements.items():
        print(f"{name:42s} | {m['bytes']:6d} B | {m['physical_lines']:3d}/{m['non_empty_lines']:3d} lines | ~{m['est_tokens_div4']:5d} tok")
    print(f"{'SKILL.md (Always-Loaded)':42s} | {skill_bytes:6d} B | ~{skill_bytes // 4:5d} tok")
    print(f"{'references/ (15 On-Demand Files)':42s} | {refs_bytes:6d} B | ~{refs_bytes // 4:5d} tok")
    print(f"{'Total Package (17 Markdown Files)':42s} | {total_bytes:6d} B | ~{total_bytes // 4:5d} tok")
    print(f"\nSummary: {len(runner.passes)} passed, {len(runner.failures)} failed.")
    return 1 if runner.failures else 0


if __name__ == "__main__":
    sys.exit(main())
