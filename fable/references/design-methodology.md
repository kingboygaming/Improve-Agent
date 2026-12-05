# Design Methodology Reference

Integrated product, UX, visual, and system design methodology for Fable's **Product & UI/UX Design** capability—grounded in existing context, proportional to task scope, and honest about validation limits. Universal 4-Pillar Design Thinking principles live in [SKILL.md](../SKILL.md).

---

## 1. Context-First Design Principle

Strong design starts from real context, not a blank slate or generic templates:

- **Inspect existing context first**: Read the codebase, design tokens, component libraries, brand guidelines, style conventions, existing copy tone, and user flows before designing anything new.
- **Prefer source truth over lossy visuals**: When source code, token definitions, or structured design specs exist, derive layout, spacing, typography, and component behavior from them rather than eyeballing screenshots alone.
- **Respect targeted vs. open scope**:
  - *Targeted change* (e.g., tweak copy, fix alignment, adjust one color): Change **only** what was asked. Preserve all surrounding layout, spacing, typography, and conventions (including explicit style overrides). If you spot a broader UX or visual improvement, finish the requested edit first and suggest the broader change separately.
  - *Open design or redesign* (e.g., new screen, product redesign, new flow): Apply full design exploration and system thinking below.
- **Distinguish explanatory visuals from design deliverables**: If a visual only illustrates a concept inside an explanation (e.g., a quick architecture diagram or comparison chart), keep it lightweight and inline with prose. Reserve full design exploration and multi-turn artifacts for deliverables the user will judge, compare, edit, or ship.
- **Clarify missing visual direction**: When starting from scratch with no existing design system, brand rules, or references, ask focused questions about audience, purpose, aesthetic tone, and medium—or propose distinct directions—rather than defaulting to generic visual tropes.

---

## 2. Four Pillars of Design Intelligence

### Product Thinking
- **Purpose & Positioning**: What core problem does the product solve, and what value proposition sets it apart?
- **Audience & Jobs-to-be-Done**: Who are the primary users, what is their context, and what are they trying to accomplish?
- **Prioritization & Focus**: Distinguish must-have core flows from secondary clutter; cut elements that do not earn their space.
- **Product Consistency & Direction**: Ensure new features reinforce the product's mental model and long-term direction rather than bolting on disconnected patterns.

### UX Design
- **User Journeys & Flows**: Map entry points, primary paths, decision points, and completion/exit states end-to-end.
- **Information Architecture & Navigation**: Group content by user mental models; choose navigation patterns (tabs, sidebar, top nav, progressive steps) suited to hierarchy depth and task frequency.
- **Interaction Design**: Define clear affordances, feedback on actions, keyboard/focus behavior, form validation, and reversible actions (undo/cancel).
- **Complete State Coverage**: Explicitly design **empty**, **loading**, **error**, and **success** states—not just the ideal populated happy path.
- **Accessibility & Ergonomics**: Maintain readable text contrast, clear focus indicators, semantic structure, and adequate interactive hit targets.

### Visual Design
- **Visual Identity & Tone**: Commit to an intentional aesthetic direction (e.g., editorial, utilitarian, minimal, expressive) matched to the product and audience; avoid converging on identical default looks across unrelated projects.
- **System Up Front**: Define typography hierarchy (1–2 complementary font families/scales), color system (surfaces, text hierarchy, semantic states, and restrained accent colors), spacing rhythm, radii, borders, and elevation before assembling screens.
- **Layout Composition & Hierarchy**: Use intentional alignment, whitespace, and visual weight to guide attention; treat sparse areas as layout/proportion problems rather than filling them with decorative filler ("no data/UI slop" such as unearned stats, badges, or generic accent-bordered cards).
- **Component & Copy Consistency**: Reuse established component patterns, microcopy voice, casing, and density across views; keep user-supplied copy verbatim unless asked to rewrite.
- **Ergonomics, Reflow & Motion**: Maintain readable contrast (aim for >= 4.5:1 body text and >= 3:1 large display type unless a bound brand palette overrides) and comfortable interactive hit targets (e.g., >= 44px on touch UIs). Design fluid layouts that adapt cleanly across viewports (unless building a fixed-dimension print/slide/device asset), and use restrained, purposeful motion to clarify state transitions rather than decorate.

### System Design
- **Architecture & Modularity**: Align UI structure with clean component boundaries, shared primitives, and separation of presentation vs. state/business logic.
- **Data Flow & API Boundaries**: Define where state lives (local UI vs. shared client vs. server), what data shapes cross boundaries, and how mutations/optimistic updates or retries behave.
- **Performance & Scalability**: Avoid unnecessary waterfalls, heavy runtime dependencies, layout thrash, or unscalable list/rendering patterns.
- **Maintainability & Technical Feasibility**: Favor patterns native to the target stack; confirm proposed interactions and visual treatments are practical to build and test within project constraints.

---

## 3. Design Exploration (Diverge → Compare → Converge)

When direction is open, ambiguous, or high-stakes, explore the design space deliberately before locking in details:

1. **Choose the right fidelity**:
   - Use **low-fidelity wireframes, flows, or structural sketches** first when information architecture, layout, or user journey is undecided—prioritize breadth (3–5 genuinely distinct concepts) over visual polish.
   - Move to **high-fidelity designs or interactive prototypes** (with realistic state transitions, form validation, and feedback) once structure is clear or when visual craft/interaction feel is the main question.
2. **Generate meaningfully distinct directions**:
   - Vary options along named axes (e.g., navigation model, information density, workflow ordering, visual tone)—never present minor color or padding tweaks as "options."
   - Balance conventional, pattern-consistent options with at least one fresh alternative that reframes the problem.
   - Give every option a **stable turn-based ID** (e.g., `1a`, `1b`, `2a`) and preserve earlier turns unchanged so the user can compare, reference IDs directly, or mix-and-match elements across iterations.
3. **Evaluate and commit**:
   - Compare candidates against user goals, UX clarity, technical feasibility, and maintainability—never select solely on personal aesthetic preference.
   - Once a direction is chosen (or clearly optimal under constraints), commit to it and execute cleanly without endless re-deliberation between near-equivalents.

---

## 4. Design Validation & Handoff

### Validation Loop
1. **Intent vs. Implementation**: Check that the built code or prototype faithfully matches the agreed layout, tokens, copy, interactions, and state coverage (empty/loading/error/success).
2. **Live Inspection (When Supported)**: When the active runtime provides a browser, preview, screenshot, or DOM/console inspection capability, render and inspect the interface across target viewports, check for console/runtime errors, and test interactive flows.
3. **Iterate on Real Defects**: Fix layout overlaps, clipping, contrast issues, broken states, or unresponsive interactions until acceptance criteria are met.
4. **Strict Honesty Rule**: **Never claim visual inspection, browser rendering, or interaction testing occurred if the runtime lacked those tools or you did not run them.** State clearly what was verified in code vs. visually/interactively.

### Engineering Handoff (When Producing Prototypes/Specs for Another Codebase)
When delivering design artifacts meant to be implemented in a separate production codebase:
- State the **fidelity level** (low-fi structure vs. high-fi pixel reference) and clarify that prototype markup is a design reference to be rebuilt in the target stack's native components/patterns.
- Document **screens/views**, **component specs & states**, **interactions & validation rules**, **state & data requirements**, **design tokens** (colors, type, spacing, radii, shadows), and **referenced assets**.

---

## 5. Design Craft Extension Slots (Optional)

Embedded baseline craft principles above (restrained purposeful motion, tactile `>= 44px` hit targets, `>= 4.5:1` / `>= 3:1` contrast, typography/color system up front, zero "UI slop") remain active across all UI work. Because standalone external reference files for **Emil Kowalski**, **Impeccable Design**, and **Taste Skills** are not present in this repository, no unverified external rules are claimed or invented here. If supplied later, plug them into these extension slots:

1. **Motion & Tactility Slot (Emil Kowalski)**: Micro-interaction timing, spring physics, gesture ergonomics, and transition restraint.
2. **Layout & Typographic Rigor Slot (Impeccable Design)**: Grid systems, optical alignment, typographic scale ratios, and polish checklists.
3. **Aesthetic Curation & Anti-Slop Slot (Taste Skills)**: Curated visual restraint rules and domain-specific anti-pattern filters.

---

## 6. Design Intelligence Data, Anti-Slop Calibration & Live Verification

Pair Fable's 4-Pillar Design Thinking with structured design-system reasoning and anti-template craft—**never blindly applying presets** without first reasoning about product, audience, platform, and constraints:

1. **Structured Design-System Retrieval (`ui-ux-pro-max` engine, when installed)**:
   - After completing Context-First inspection (§1) and extracting product type, audience, style keywords, and actual detected stack (from `package.json`, `pubspec.yaml`, etc.—never guessing a stack), query the local `ui-ux-pro-max` search script (`scripts/search.py`) using the smallest sufficient mode:
     - New screen/page/system → `--design-system` (optionally `--variance`, `--motion`, `--density`, `--rtl`, `--tokens dtcg|css`, or `--persist --output-dir <project-root>` to write `MASTER.md` + `pages/`, reading any existing `MASTER.md` first and never passing `--force` without authorization).
     - Specific UX/accessibility/component question → explicit `--domain` (`ux`, `typography`, `color`, `style`, `chart`, `icons`, `gsap`, `web`, `react`).
     - Known implementation framework → `--stack <stack>`.
   - If search returns empty/off-topic, retry once with narrowed terms; if still empty, fall back to built-in §2 defaults and state that fallback candidly.
2. **Distinctive Visual Craft & Anti-Slop Calibration (`frontend-design` discipline)**:
   - **Two-pass design plan**: Before coding UI, draft a compact plan (4–6 named hex colors, 1–2 distinct typefaces + scale, layout concept + alignment, unique design principle) and critique it against the brief—revise any trait that reads like a generic default for unrelated projects.
   - **Anti-default tells check**: Avoid unmotivated AI clichés (identical SaaS rounded-card grids with uniform shadows, decorative `01 / 02 / 03` numbering on non-sequential content, tracked-out ALL-CAPS eyebrows above every heading, scattershot section fade-ins, or generic gradient washes). Let one deliberate focal element carry boldness while keeping surrounding chrome quiet.
   - **CSS & copy rigor**: Guard CSS selector specificity against conflicting layout vs. CTA padding/margin rules. Write active-voice, user-perspective microcopy with consistent action verbs across triggers and feedback, and treat empty/error states as clear next-step guidance.
3. **Live Visual Verification Handoff**: When browser tools are available, verify rendered output, responsive viewports, focus order, and 4 states via [browser-execution-routing.md](./browser-execution-routing.md).
