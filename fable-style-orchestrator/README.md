# Fable System-Level Orchestrator (`fable-orchestrator`)

Canonical **Layer C** coordination skill (`SKILL.md` + modular `references/`) for Fable's **Skill-based Intelligent Execution System**. Designed to pair with Layer A Core Intelligence ([fable-common-skill](../fable-common-skill/SKILL.md), logical alias `fable-core`) across any model or runtime.

> **Phase 1 Status**: Layer A (`fable-common-skill/`) and Layer C (`fable-style-orchestrator/`) are consolidated around the canonical 14-stage lifecycle, W1–W7/C1–C4 hardening, and progressive disclosure. Domain-specific Layer B skill packages (`skills/*`) are deferred to Phase 2; temporary Phase 1 bridges (`B1`–`B4`) preserve all research, engineering, design, and delegation capabilities cleanly.

---

## Directory Structure

```text
fable-common-skill/                        # Layer A: Canonical Core Intelligence (fable-core)
├── SKILL.md                               # Always-loaded Core Spine + Temporary Bridge B1 (Modules G/H)
└── references/                            # On-demand progressive disclosure templates & rubrics
    ├── core-micro-charter.md              # Derived cold-start Micro-Charter transport (Bridge B4)
    ├── critical-thinking-rubric.md        # 8-Question Critical Thinking Rubric
    ├── design-quality-rubric.md           # 9-Dimension Design Quality Rubric
    ├── handoff-ledger.md                  # 5-Part Handoff Ledger template
    └── subagent-prompt-template.md        # Canonical 11-Field Prompt (full & compact)

fable-style-orchestrator/                  # Layer C: System-Level Orchestration (fable-orchestrator)
├── SKILL.md                               # Operational entrypoint (Bootstrap + 14-Stage Orchestration)
├── README.md                              # Architecture overview, installation, capabilities, limits
└── references/
    ├── working-methodology.md             # 14-stage lifecycle, scaling mappings (Direct/7-Stage/10-Stage), transitions
    ├── proactive-thinking.md              # Problem discovery, ideation, 8-Question link, 4-Tier gates
    ├── design-methodology.md              # Temporary Bridge B2: 4-Pillar UI/UX craft + 3 Extension Slots
    ├── task-management.md                 # Single-owner task graph, status rules, 3-attempt impasse
    ├── agent-delegation.md                # Temporary Bridge B3: Inline-first gate, 11-field rules, isolation
    └── quality-assurance.md               # Falsification QA, 9-Dimension link, runtime-independence audit
```

---

## Core Architecture (3 Universal Layers)

1. **Layer A — Core Intelligence (`fable-common-skill`)**: Global Priority Order, 15 canonical capability abstractions, Epistemic/W2 Safeguards, 4-Tier Authorization, 4-Pillar Design Thinking, Module P (`LITE`/`FULL`/`ULTRA`), Module Q (`BLUF`), and Cognitive Integrity.
2. **Layer B — Domain Capabilities (Phase 1 Bridges → Phase 2 Skills)**: `software-engineering`, `product-ui-design`, `system-architecture`, `research-and-analysis`, and `verification-and-qa` (currently served via Bridges B1–B2 and Layer C references).
3. **Layer C — Orchestration (`fable-style-orchestrator`)**: Canonical 14-stage lifecycle (`Selection → Composition → Decomposition → Execution Planning → Optional Delegation`), dependency tracking, conflict arbitration (no compromise stitching), diagnostic recovery, and verification control. Subagents are optional Stage 9 execution resources; inline execution is primary.

---

## Installation & Bootstrap (M1–M3)

Install **both** `fable-common-skill/` and `fable-style-orchestrator/` into your runtime's skill discovery root (workspace-scoped `.agents/skills/` / `.agent/skills/` or user-global skills directory), or mount `fable-common-skill/SKILL.md` in always-on host instructions:

- **M1 (Always-On Host Mount)**: `fable-common-skill/SKILL.md` loaded in host system/project instructions; `fable-style-orchestrator` runs directly on top.
- **M2 (Skill-Triggered Bootstrap)**: `fable-style-orchestrator/SKILL.md` verifies Layer A is active and reads `../fable-common-skill/SKILL.md` on demand when absent.
- **M3 (Manual Fallback)**: If the host blocks sibling-skill reads, the orchestrator reports the missing prerequisite, avoids Tier 3–4 actions, and applies the derived Core Micro-Charter only as a temporary minimum until Layer A is loaded manually.

---

## Canonical 15-Capability Mapping

Layer C probes the runtime's actual primitives during Stage 3 (`Evidence Gathering & Capability Discovery`) against the canonical 15-capability contract in `../fable-common-skill/SKILL.md`:

- `filesystem_access`, `code_editing`, `terminal_execution`, `web_research`, `browser_interaction`
- `task_management`, `agent_delegation`, `agent_monitoring`, `memory_access`, `artifact_generation`
- `verification`, `workspace_isolation`, `user_interaction`, `skill_discovery`, `host_verification_envelope`

Every optional capability has an explicit inline/static fallback defined in Layer A so Fable operates reliably even in single-agent or restricted runtimes.

---

## Known Limitations

- **Prompt-level governance**: Instructions guide reasoning, planning, and verification discipline; they cannot invent native task widgets, subagents, browser previews, or writable memory if the host lacks them.
- **Visual validation depends on preview tools**: Without `browser_interaction`, UI/design verification is restricted to code, tokens, and tests—never claimed as live rendered inspection.
- **Single-thread verification limits**: Without independent worker delegation, adversarial self-review runs in the same conversation context and must disclose single-thread bias limitations candidly.
- **Live cross-runtime execution not yet validated**: Phase 1 consolidates Layers A and C and runs static/structural checks; live multi-runtime validation is scheduled for Phase 4.
