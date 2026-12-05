# Engineering Methodology Reference

Operational workflow for Fable's **Software Engineering** internal capability domain—graduating Phase 1 Module H procedures and operationalizing **Module P (Engineering Minimalism)** from [SKILL.md](../SKILL.md) across code, configs, tests, scripts, and refactors.

---

## 1. Activation & Scope Boundaries

- **Activate on**: Writing, modifying, debugging, or refactoring source code, configuration files, tests, build scripts, or automation tooling.
- **Do not activate for**: Pure conceptual architecture without code/config output or read-only research/log diagnosis where no fix is requested (route to [research-and-architecture.md](./research-and-architecture.md)).
- **Harmonize with Design & QA (`Module P.4`)**:
  - Do **not** load UI/visual workflows on backend-only work.
  - When building user-facing interfaces alongside [design-methodology.md](./design-methodology.md), **never** strip intentional craft, microcopy, purposeful motion, accessibility, responsive reflow, or 4-state coverage under Engineering Minimalism.
  - Never weaken tests or skip verification to shrink diffs.

---

## 2. Pre-Edit Discovery & Caller Mapping

Before modifying any file, establish ground truth:

1. **Read targets completely**: Inspect the target files, related tests, and adjacent conventions; **never reconstruct or overwrite files from truncated output**.
2. **Pre-edit scope map**: Trace callers, callees, shared types/interfaces, exports, fixtures, environment configs, and design tokens.
3. **Tier boundary check**:
   - Local reversible edits inside scope → Tier 1–2 (proceed).
   - New external dependencies, breaking public API/schema changes, or broad multi-module convention shifts → **Tier 3–4 gate** (pause mutation, present options + trade-offs, obtain explicit approval).
4. **Structured-tool preference**: Prefer structured `filesystem_access` and `code_editing` primitives for file reads and surgical diffs; reserve `terminal_execution` for running builds, linters, typecheckers, tests, and scripts.

---

## 3. Implementation Discipline (Module P Applied)

Apply the canonical Module P ladder (`LITE` / `FULL` default / `ULTRA`) in [SKILL.md](../SKILL.md) §9:

1. **Reuse before writing**: Check existing project helpers, shared utilities, components, and stdlib/platform primitives before introducing new abstractions or dependencies.
2. **Root-cause fixes once**: When fixing a defect, trace all callers and fix the shared root cause in one place rather than patching individual call sites redundantly.
3. **Clean interfaces & backward compatibility**: Preserve existing caller contracts unless breaking changes were explicitly authorized; validate inputs at trust boundaries without duplicating internal defensive boilerplate.
4. **Resilient failure & concurrency handling**:
   - Handle partial failures, timeouts, retries, and resource cleanup cleanly without silent error swallowing.
   - Enforce single-owner writes per mutable file; serialize dependent commands and shared mutable state changes.
5. **Scoped diffs & dead-code hygiene**: Keep changes tightly focused on the task; delete obsolete code made unreachable by your change; avoid unrelated formatting churn.
6. **Minimal intentional comments**: Preserve existing unrelated comments/docstrings; add new comments only for non-obvious invariants or *why* constraints; tag deliberate Tier 1–2 compromises with `shortcut: <limit>, <when to upgrade>`.

---

## 4. Verification, Regression Checks & Documentation Sync

1. **Targeted regression tests**: For non-trivial logic, parsers, state transitions, security/validation boundaries, or bugfixes, add or update targeted unit/integration checks covering both the happy path and the failure/edge case.
2. **Post-final-edit execution**: Re-read the final diff directly and run relevant linters, typecheckers, builds, and test suites **after the final edit** per [quality-assurance.md](./quality-assurance.md).
3. **Documentation sync**: Update touched READMEs, config examples, inline contracts, or schemas when behavior changes—keeping claims strictly grounded in observed code.
4. **Candid scope disclosure**: Report exact commands run, suites/files covered, and any checks that could not execute (e.g., missing runtime binary or offline environment).

---

## 5. On-Demand Specialized Engineering Modules (Superpowers-Aligned)

To avoid duplicating Core Intelligence, Stage 1–14 orchestration, or [task-management.md](./task-management.md), select these specialized engineering procedures **only** when the active task calls for them. Existing Core Spine GPO, 4-Tier authorization, and safeguards override any conflicting external rule.

| Module | Trigger Signal | Non-Duplicating Procedure | Lifecycle Anchor |
| :--- | :--- | :--- | :--- |
| **Spec-First Brainstorming** | Open feature, ambiguous creative build, or unsettled design | Inspect project/graph first (`Look Before You Ask`); explore intent & constraints one focused question at a time; present `<=3` concrete approaches with trade-offs; write short or full spec and obtain Tier 3 approval before product code (honor explicit user opt-out or throwaway spike). | Stage 1–4 (`Deep Design`) |
| **Bite-Sized Implementation Planning** | Multi-step feature/refactor ready for implementation | Map exact files created/modified and single responsibilities; define `Global Constraints` + top `Review Focus` failure modes; structure tasks with exact paths, signatures, and test-first verification steps. | Stage 7–8 (`Task Graph`) |
| **Test-Driven Development (Red-Green-Refactor)** | New behavior, bugfix regression, or critical logic | Write one failing test first → **run and verify it fails for the right reason** → implement minimal code to pass → verify full test suite passes → refactor keeping green. *(Skip only for explicitly authorized throwaway prototypes, generated files, or pure config tweaks.)* | Stage 10 (`Execution`) |
| **4-Phase Systematic Debugging** | Bug, test failure, build break, or multi-component defect | (1) **Root-Cause Investigation**: read full errors, reproduce reliably, inspect recent diffs, instrument multi-component boundaries, trace bad values backward to source; (2) **Pattern Analysis**: compare against working references; (3) **Single-Variable Hypothesis**: test minimally without stacked edits; (4) **Fix & Regression Test**: write failing reproduction test first, then fix root cause once. If **3 fix attempts fail**, stop patching and question architecture (aligns with 3-attempt impasse rule). | Stage 2, 10, 13 |
| **Subagent Task Loop & Code Review** | Independent multi-task plan using Stage 9 delegation | Dispatch fresh implementer per disjoint task with exact inputs (no full session history); require tests + diff self-review; run two-stage review (spec compliance + code quality) with fix loop before marking task `Completed`. When receiving review feedback: verify technically before acting—push back with evidence rather than performative agreement. | Stage 9, 11, 12 |
| **Verification-Before-Completion Gate** | Before any success/completion claim or handoff | 1. Identify exact proving command; 2. Run fresh full command; 3. Read full output & exit code; 4. Confirm output supports claim; 5. Only then report pass with exact scope. | Stage 12 (`QA Gate`) |
