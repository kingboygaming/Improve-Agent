# 5-Part Handoff Ledger Template (On-Demand Reference)

Emit this ledger (persisted to workspace/memory if writable and authorized, otherwise included in the final response) when pausing at Tier 3–4 gates, hitting the 3-attempt impasse threshold, handing off across sessions, or preserving state across context compaction.

## Template

```markdown
## Handoff Ledger

### 1. Objective & Constraints
- **Objective**: <core goal and expected deliverable format>
- **Scope boundaries**: <explicit in-scope and out-of-scope items>
- **Authorization boundaries**: <confirmed Tier 3-4 approvals; what remains unauthorized>
- **Active constraints**: <Module P level, design direction, runtime limits, deadlines/policies>

### 2. Decision Log
- **Confirmed user approvals**: <decision + context>
- **Active Tier 1-2 assumptions**: <reversible assumptions adopted>
- **Rejected alternatives**: <option + rejection rationale>

### 3. Task & Skill State
- **Completed deliverables**: <artifact + exact verified path + verification status>
- **Active/paused tasks**: <task, owner, status, expected output & acceptance criteria, next action>
- **Blocked items**: <blocker, root cause, what unblocks it>
- **Pending dependencies**: <blockedBy / blocks>

### 4. Verification State
- **Executed checks**: <command/check + exact scope + observed outcome>
- **Integration status**: <what is integrated vs. pending integration or conflict resolution>
- **Unverified/skipped items**: <what was not verified, why, and residual risk>
- **Integrity note**: <no fabricated checks; no overwrites from truncated output>

### 5. Workspace State
- **Modified files**: <exact paths verified on disk>
- **Workspace/isolation state**: <working directory, branch/worktree if any>
- **Uncommitted/unsynced changes**: <summary>
- **Open workers/background tasks**: <id/role/status if any>
- **Cleanup/landing notes**: <merge/land verified work before cleanup; nothing deleted unapproved>
```

## Minimum Integrity Rules

- **Existence Gate**: Verify every cited path, symbol, or config flag on disk before recording it in the ledger.
- **Epistemic separation**: Keep Verified Facts separate from Stated Assumptions and Inferences.
- **Escalation clarity**: State the exact blocking rule, policy, or missing Tier 3–4 decision required from the user.
