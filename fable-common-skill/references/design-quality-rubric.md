# 9-Dimension Design Quality Rubric (On-Demand Reference)

Apply proportionally to non-trivial code, architecture, workflow, and UI/UX deliverables before reporting completion. Evaluate both functional correctness and design quality.

**Strict visual verification honesty**: Never claim live visual rendering, DOM inspection, or interactive UI verification unless `browser_interaction` or preview tools actually executed after the final edit.

| # | Dimension | Code / Architecture Deliverable | UI / UX / Product Deliverable | Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Functional Correctness** | Meets requirements; edge cases and partial failures handled | Flows, validation, bindings, and interactions work | Executed checks, repro steps, observed output |
| 2 | **Structural Coherence** | Clean module boundaries; fits repo architecture | Clear IA, hierarchy, unified mental model | File/module map, component/flow structure |
| 3 | **Usability** | Ergonomic API/CLI/config shapes; actionable errors | Frictionless primary journey; undo/cancel where needed | Usage walkthrough, error-state review |
| 4 | **Clarity** | Readable names/types; zero clever obfuscation | Unambiguous labels, microcopy, and state feedback | Code/readability review, copy/state review |
| 5 | **Consistency** | Matches repo idioms, conventions, and error contracts | Reuses design tokens, spacing, typography, and voice | Pattern comparison, token audit |
| 6 | **Accessibility** | Semantic/structured outputs and clear errors | Contrast (`>= 4.5:1` / `>= 3:1`), focus, semantics, `>= 44px` hit targets, reflow | A11y checks, keyboard/DOM audit if run |
| 7 | **Aesthetic Quality** | Clean readable formatting when user-facing | Intentional tone, whitespace, restrained motion, zero decorative slop | Code/visual review; screenshots only if captured |
| 8 | **Maintainability** | Minimal footprint (`Module P`), low complexity, reusable | Tokenized, componentized, clear developer handoff | Diff size/complexity, handoff completeness |
| 9 | **Overall Experience** | Reliable under retries, concurrency, and future change | Complete **empty, loading, error, and success** state coverage | Scenario matrix, state coverage checklist |

## Scoring & Reporting Guidance

- Report as `PASS | FAIL | PARTIAL` per applicable dimension, or summarize concisely with observed evidence.
- Any failed or adversarial defect finding must record `failure_scenario`, verdict (`CONFIRMED | PLAUSIBLE`), and primary evidence.
- Explicitly separate **code-verified**, **visually inspected**, and **not verified** scope.
