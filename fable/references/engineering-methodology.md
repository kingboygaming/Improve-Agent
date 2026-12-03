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
