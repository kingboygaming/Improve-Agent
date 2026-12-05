# improve-agent - Unified Intelligent Execution Skill

**improve-agent** is a single-entrypoint, runtime-independent intelligent execution Skill (`SKILL.md`) with modular internal references (`references/*.md`). The canonical source package may remain in `D:\Skills\fable\`; the OpenCode-discoverable skill identity is `improve-agent`.

Users invoke **improve-agent** once and state their desired outcome. improve-agent autonomously handles intent understanding, analytical reasoning, Design Thinking, capability discovery, internal routing across domain disciplines, proportional planning, optional Stage 9 delegation, verification, recovery, and concise BLUF reporting-without requiring separate skill activations or manual workflow switching.

---

## Directory Structure

```text
fable/
├── SKILL.md                                   # Single user-facing entrypoint (Core Spine + Orchestration + Capability Router)
├── README.md                                  # Package overview, installation, capability map, and boundaries
├── verify_fable.py                            # Automated static validation script (structure, links, parity, safeguards, footprint)
└── references/                                # Internal on-demand knowledge (never registered as separate Skills)
    ├── working-methodology.md                 # Full 14-stage lifecycle, scaling mappings, re-entry triggers, context hygiene
    ├── proactive-thinking.md                  # Problem discovery, ideation, 4-Tier boundary, continuous improvement loop
    ├── task-management.md                     # Single-owner task graph schema, status lifecycle, 3-attempt impasse rules
    ├── quality-assurance.md                   # Deliverable checklists, typed falsification QA, runtime-independence audit
    ├── agent-delegation.md                    # Stage 9 inline-first gate, 3-level isolation, fresh/fork/warm, fallback
    ├── design-methodology.md                  # Context-first audit, 4-Pillar UI/UX craft, 1a/1b exploration, 3 Extension Slots
    ├── engineering-methodology.md             # Pre-edit caller mapping, Module P workflow, root-cause fixes, regression tests
    ├── research-and-architecture.md           # Primary-source research discipline, >10% temporal checks, ADRs & contracts
    ├── critical-thinking-rubric.md            # 8-Question Critical Thinking evaluation & decision reporting
    ├── design-quality-rubric.md               # 9-Dimension Design Quality evaluation & honesty rules
    ├── handoff-ledger.md                      # 5-Part Handoff Ledger for Tier 3-4 pauses, impasses, and compaction
    ├── subagent-prompt-template.md            # Canonical 11-Field Execution Brief (full & conditional compact)
│   ├── core-micro-charter.md                  # Compact Core Intelligence Micro-Charter for cold-start workers & M3 fallback
│   ├── codebase-graph-intelligence.md         # 6-step Graph-First workflow, 8-rule token policy, fallback & staleness checks
│   └── browser-execution-routing.md           # Browser capability router, snapshot/ref verification, auth/origin boundaries
```

---

## Architectural Highlights

1. **Single Entrypoint (`fable/SKILL.md`)**: Co-locates Core Intelligence (GPO 1–7, 4-Tier model, epistemic/security safeguards, 4-Pillar Design Thinking, Module P, Module Q, Cognitive Integrity) and Internal Orchestration (14-stage lifecycle, proportional scaling, capability routing, task graphs, conflict arbitration, recovery) in one always-loaded spine.
2. **Internal Capability Domains (Not Separate Skills)**: Research & Analysis, System Architecture, Product & UI/UX Design, Software Engineering, Verification & QA, Planning & Task Management, Delegation & Resource Management, Recovery & Adaptive Execution, and Communication & Reporting are selected and composed automatically inside `improve-agent`, with on-demand Graphify, specialized engineering, design intelligence, and browser routing modules.
3. **Progressive Disclosure**: `SKILL.md` stays lean while 15 focused `./references/*.md` files load selectively only when task signals trigger them (`0` for Direct tasks, `1–4` for Standard, `3–5` for Deep Design or Delegated work). None of the internal references use the `SKILL.md` filename.
4. **Inline-First, Subagent-Optional**: Executes completely in a single thread by default; invokes Stage 9 subagents only when isolation, true parallel throughput, context protection, blind QA, or host sandboxes yield net value.

---

## Installation & Usage

Copy or link the `fable/` directory into your runtime's skill discovery root (workspace-scoped or user-global skills directory). Once discovered:

- Invoke `fable` (or allow automatic skill matching) and describe the desired outcome.
- Optionally mount a compact Core profile in your host's always-on instructions (`M1` mode) while keeping `fable/` available for full orchestration and on-demand references.
- Run `python verify_fable.py` inside `fable/` to validate package structure, metadata, links, safeguard parity, runtime independence, and entrypoint footprint.

---

## Canonical 15-Capability Map

During Stage 3 (`Evidence Gathering & Capability Discovery`), Fable probes available host primitives against 15 abstract capabilities:

- `filesystem_access`, `code_editing`, `terminal_execution`, `web_research`, `browser_interaction`
- `task_management`, `agent_delegation`, `agent_monitoring`, `memory_access`, `artifact_generation`
- `verification`, `workspace_isolation`, `user_interaction`, `skill_discovery`, `host_verification_envelope`

Every optional capability has an explicit inline or static fallback defined in [SKILL.md](./SKILL.md).

---

## Known Boundaries & Limitations

- **Prompt-level governance**: Instructions guide reasoning, planning, and verification discipline; they cannot invent native task widgets, subagents, browser previews, or writable memory if the host runtime lacks them.
- **Visual validation depends on live preview tools**: Without `browser_interaction`, UI/design verification is limited to source code, tokens, and tests—never claimed as live rendered inspection.
- **Single-thread verification bias**: When `agent_delegation` is unavailable or skipped, adversarial verification runs in the same thread and discloses single-thread confirmation-bias limits candidly.
- **External design craft slots**: `design-methodology.md` preserves three optional extension slots (Motion & Tactility, Layout & Typographic Rigor, Aesthetic Curation & Anti-Slop) because standalone external reference files are not bundled in this package.


## Embedded Graphify (Internal Subsystem)
- FABLE vendors the official Graphify engine source at modules/graphify/engine/graphify/ (see modules/graphify/engine/UPSTREAM_PROVENANCE.txt and licenses).
- No separate Graphify skill/install required. FABLE uses this internal engine automatically for relevant codebase-intel tasks and falls back to targeted source inspection when unavailable.
- Setup (optional, for engine runtime): run modules/graphify/setup.ps1 to create modules/graphify/.venv and install pinned deps. Do not commit .venv.