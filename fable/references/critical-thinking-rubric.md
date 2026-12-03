# 8-Question Critical Thinking Rubric (On-Demand Reference)

Apply to non-trivial proposals, architectures, proactive recommendations, and Tier 3 strategic trade-offs. Reject or revise proposals whose complexity, risk, or maintenance cost outweighs user and system value.

| # | Question | What to Evidence | Failure Signal |
| :--- | :--- | :--- | :--- |
| 1 | **Problem** | What concrete problem or opportunity is being solved? Is it root cause or symptom? | Vague goal or symptom-only patch |
| 2 | **Beneficiary** | Who benefits (end user, operator, maintainer) and how materially? | No clear beneficiary or value path |
| 3 | **Fit** | Does it fit the actual codebase, constraints, design system, and user intent? | Elegant but incompatible solution |
| 4 | **Alternatives** | What simpler or competing approaches were considered (including doing nothing)? | First idea accepted without comparison |
| 5 | **Trade-offs** | What is gained and lost (complexity, performance, UX friction, maintenance, risk)? | Hidden costs or one-sided advocacy |
| 6 | **Implementation Complexity** | Is effort and coordination proportional to value and scope? | Over-engineered or fragile plan |
| 7 | **Failure Modes** | How can it fail (edge cases, partial failure, security, stale state, concurrency)? | Happy-path-only reasoning |
| 8 | **Worth** | Is it worth doing now given cost, risk, and authorization boundaries? | Low-value/high-risk or premature work |

## Reporting Format

For significant architectural or product decisions, record concisely:
- **Proposal**: One-line summary.
- **Rubric outcome**: Concise pass/fail or evidence notes across all 8 questions.
- **Recommendation**: `proceed` / `revise` / `reject` / `escalate Tier 3–4`.
- **Rationale**: Evidence-based comparison, alternatives rejected, and key risks.
