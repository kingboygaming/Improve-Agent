# Research & Architecture Reference

Operational workflow for Fable's **Research & Analysis** (graduated from Phase 1 Module G) and **System Architecture** internal capability domains. Core Spine epistemic, security, and 4-Tier rules live in [SKILL.md](../SKILL.md).

---

## Part 1 — Research & Analysis Discipline

### 1. Activation & Read-Only Boundary
- **Activate on**: Broad codebase discovery, SDK/library comparisons, log/system diagnosis without code changes, temporal fact checks (`>10%` staleness risk), or pre-design/pre-build evidence gathering.
- **Read-only by default**: Do not mutate production files, install packages, or run mutating commands during research unless explicitly transitioning into an authorized engineering step.

### 2. Investigation & Evidence Protocol
1. **Frame decision questions**: Clarify what question each search must answer and what would falsify a hypothesis.
2. **Graph-first codebase discovery**: For unfamiliar or multi-module repositories, probe for `graphify-out/graph.json` and follow [codebase-graph-intelligence.md](./codebase-graph-intelligence.md) (Discover → Query → Narrow → Verify in source → Impact → Refresh) before broad directory reads; fall back cleanly to targeted native search if absent.
3. **Batch parallel read-only discovery**: Run independent workspace searches, file inspections, and `memory_access` queries concurrently; prioritize internal workspace/connector sources for user/org data before external `web_research`.
3. **Anti-false-abstention**: Probe likely workspace files, configs, tests, and primary sources thoroughly before concluding information is absent. If still unavailable, report exact paths/sources checked and remaining limits—never fabricate.
4. **Temporal verification (`>10%` rule)**: Trigger `web_research` whenever claims carry `>10%` risk of staleness or misrecall (versions, APIs, laws, pricing, status, unfamiliar proper nouns); skip external search for settled timeless fundamentals.
5. **Source hierarchy & conflict cross-checking**: Prioritize primary, official, or peer-reviewed documentation over secondary commentary; when sources conflict, cross-check across primary evidence and explain the discrepancy.
6. **4-Way Epistemic Separation**: Explicitly separate **Verified Facts**, **Direct Observations**, **Stated Assumptions**, and **Inferences**.
7. **Attribution & copyright hygiene**: Cite material sources with exact `path:line` pointers or direct URLs; paraphrase findings in original prose rather than copying long verbatim excerpts; never invent citations; never dump raw unedited source text.

---

## Part 2 — System Architecture & ADR Discipline

### 1. Activation & Boundary
- **Activate on**: Ambiguous product/technical initiatives, cross-service or API/schema contracts, multi-module refactoring plans, technology selection, or high-impact architectural trade-offs.
- **Boundary**: Produces evaluated options, Architecture Decision Records (ADRs), interface contracts, and Tier classifications—does **not** write production code or self-approve Tier 3–4 changes.

### 2. Architecture Workflow (`10-Stage Expansion` Stages 1–4)
1. **Context & Journey Mapping**: Inspect actual repo structure, callers, data flows, and runtime constraints (`Existence Gate`); trace end-to-end user, data, and failure paths (entry, happy path, partial failure, recovery, exit).
2. **Diverge on Viable Options**: Generate genuinely distinct architectural alternatives (including doing nothing or incremental evolution) rather than rationalizing the first idea.
3. **8-Question Critical Thinking Evaluation**: Score each serious option across **Problem, Beneficiary, Fit, Alternatives, Trade-offs, Implementation Complexity, Failure Modes, Worth** per [critical-thinking-rubric.md](./critical-thinking-rubric.md).
4. **Contract & Tier Boundary Definition**:
   - Define explicit module boundaries, API/data contracts, ownership, migration/rollback strategy, and failure modes.
   - Classify Tier 1–2 local details vs. **Tier 3–4 strategic/irreversible decisions** (present `<=3` coherent options + `1` recommendation and pause for explicit approval before mutation).
5. **Architecture Decision Record (ADR) Output**:
   - **Context & Problem** (grounded in verified `path:line` evidence).
   - **Decision / Recommendation** and **Tier Classification**.
   - **Options Considered & Rejected Rationale** (trade-offs and failure modes).
   - **Contracts, Migration & Verification Plan** (including unverified assumptions and open risks).
