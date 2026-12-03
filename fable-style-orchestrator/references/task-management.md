# Task Management Reference

Layer C reference for dependency-ordered task graphs, single-owner write discipline, status transitions, and 3-attempt impasse tracking within the canonical 14-stage lifecycle. Core rules live in [fable-common-skill](../../fable-common-skill/SKILL.md).

---

## 1. When to Create a Task Graph

- **Create structured tasks when**: Work spans `>= 3` distinct steps, coordinates multiple files/modules/deliverables, spans exploration/design/implementation/verification stages, or uses Stage 9 delegation.
- **Skip task-list overhead when**: The request is conversational, a quick lookup, or a single straightforward edit (`Direct` scaling).

---

## 2. Canonical Task Schema

Map these fields to the runtime's native `task_management` widget or a compact in-context table:

| Field | Guidance |
| :--- | :--- |
| **Task Name** | Short imperative title (2–6 words). |
| **Description** | Concrete scope, target paths/modules, active Skill role, decision tier, constraints. |
| **Status** | `Pending`, `In Progress`, `Completed`, `Blocked`, `Cancelled`. |
| **Priority** | `High` (critical path / blocker), `Medium` (core deliverable), `Low` (cleanup). |
| **Dependencies** | `blockedBy` (upstream prerequisites) and `blocks` (downstream consumers). |
| **Assigned Executor** | `Primary (Inline)` or bounded Stage 9 worker role/ID (**single owner per mutable file**). |
| **Expected Output** | Specific artifact(s), verified diff, synthesis, ADR, or check result. |
| **Completion Criteria** | Objective done gate verified post-final-edit. |

---

## 3. Exploration, Tier Gates & Recommendations

- Track authorized discovery/design steps explicitly in Deep Design (`10-Stage Expansion`) workflows.
- Gate downstream implementation (`blockedBy` / `Blocked`) on **Tier 3–4** user approvals.
- **Never queue unapproved proactive ideas as active tasks**: keep them in **Observations / Recommendations** in the final report.

---

## 4. Status Lifecycle & Mandatory Rules

```text
Pending ──▶ In Progress ──▶ Completed
   │             │
   │             ├──▶ Blocked ──▶ In Progress
   │             │
   └─────────────┴──▶ Cancelled
```

1. **Read before update**: Inspect current task state before updating statuses or dependencies.
2. **Mark `In Progress` before starting**: Reflect active work accurately (parallel only when genuinely concurrent).
3. **Strict `Completed` gate**: Mark `Completed` **only** after post-final-edit verification passes. Never mark `Completed` if checks fail, work is partial/stubbed, or dependencies are missing.
4. **3-Attempt Same-Blocker Impasse Rule (`Blocked`)**: Diagnose errors and adapt parameters or capability fallbacks before retrying. Transition to `Blocked` only when the **same underlying blocker persists across 3 consecutive distinct recovery attempts** with no authorized path forward, or when explicit Tier 3–4 approval / external human input is required. Record blocker root cause, what unblocks it, and emit [handoff-ledger.md](../../fable-common-skill/references/handoff-ledger.md).
5. **Clean cancellation**: Mark superseded or rubric-rejected tasks `Cancelled` rather than leaving stale `Pending` items.
6. **Mandatory Verification Task**: Every non-trivial task graph must end with a dedicated verification task (`verification-and-qa` discipline) checking deliverables against requirements, acceptance criteria, and design intent.

---

## 5. Runtime Adaptation

- **Native `task_management` tool**: Use it as single source of truth; avoid duplicate todo files unless requested.
- **No native task tool**: Maintain a compact structured task table in working context (or a single scratch/handoff file only when cross-session persistence is needed).
- **Restricted status enums**: Map `Blocked` via blocker notes/dependencies and `Cancelled` via `skipped`/`deleted` while preserving cancellation rationale in working state.
