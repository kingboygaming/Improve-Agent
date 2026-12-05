# Codebase Graph Intelligence Reference (Graphify-First)

First-class optional codebase intelligence workflow for `improve-agent`. Reduces unnecessary full-file reading and context consumption during codebase exploration, dependency tracing, architecture analysis, and impact assessment—while keeping direct source verification mandatory and never blocking when graph tooling is absent. Core Spine rules live in [SKILL.md](../SKILL.md).

---

## 1. Core Objective & Activation

Activate automatically during **Stage 3 (Evidence Gathering & Capability Discovery)** and **Stage 5–6 (Capability Selection)** whenever a task involves an unfamiliar, multi-module, or non-trivial codebase requiring understanding of:
- Project structure, communities, and architectural boundaries
- Module relationships, imports, and dependency chains
- Function, class, and call/inheritance relationships
- Data flow and cross-file implementation paths
- Blast radius and cross-module regression impact before edits

Do **not** force graph construction for a single targeted symbol/line lookup in a small, already-known file (`Direct` scaling): use targeted search + direct selective read.

---

## 2. Six-Step Graph-First Codebase Workflow

Follow this sequence when exploring or modifying a non-trivial codebase:

### Step 1 — Discover
Probe the workspace before reading source directories wholesale:
1. Identify project root, primary language(s)/framework(s), and existing documentation/manifests.
2. Check for an existing codebase graph (`graphify-out/graph.json`, `graphify-out/GRAPH_REPORT.md`, `graphify-out/manifest.json`, `graphify-out/wiki/index.md`).
3. Probe available Graphify execution paths (prefer FABLE internal engine):
   - **FABLE internal engine (default):** `modules/graphify/engine/graphify` via wrapper `modules/graphify/scripts/graphify_run.ps1|.cmd` or `python -m graphify` with `PYTHONPATH=<fable>/modules/graphify/engine` and `GRAPHIFY_PYTHON=<fable>/modules/graphify/.venv/Scripts/python.exe` (or env overrides `GRAPHIFY_ENGINE`/`GRAPHIFY_PYTHON`).
   - **First-time local setup (once):** run `modules/graphify/setup.ps1` to create `modules/graphify/.venv` and install pinned deps. Probe readiness: `python modules/graphify/scripts/graphify_probe.py <project>`. If probe reports missing deps/engine, do not treat graph as usable.
   - **MCP tools** (e.g., `query_graph`, `affected`, `get_node`, `get_neighbors`, `get_section`, `get_community`, `god_nodes`, `graph_stats`, `shortest_path`, `import_cycles`), if exposed by the host.
   - **CLI** (`graphify query`, `graphify path`, `graphify explain`, `graphify update`, `graphify hook status`), if on `PATH`.
   - **Python library + `networkx` fallback**: `graphify` package modules (`detect`, `serve`, `affected`, `benchmark`, `cluster`, `analyze`) or direct `networkx` traversal over `graphify-out/graph.json`. Note: AST extraction (`graphify.extract`) requires `tree-sitter` bindings; querying an existing `graph.json` requires only `networkx`.

### Step 2 — Understand Through Graphify
When `graphify-out/graph.json` exists (or after a fast AST-only build on an unfamiliar large code corpus), query the graph **before** broad grep or bulk file reads:
- **Constrained vocabulary expansion**: Match user terms against actual node labels in the graph so wording mismatches do not return empty results; never invent node names.
- **Targeted query modes**:
  - Broad neighborhood / "what connects to X?" → BFS traversal (`query_graph` / `graphify query "<terms>" --budget 1500`).
  - Specific call or data chain / "how does X reach Y?" → DFS (`--dfs`) or `shortest_path` / `graphify path "<A>" "<B>"`.
  - Focused symbol/concept → `get_node` / `graphify explain "<Symbol>"`.
  - Markdown doc section → `get_section` / `graphify section "<Heading>"` instead of opening full `.md` files.
  - Architecture overview → `god_nodes`, community list, or `GRAPH_REPORT.md` **only** when narrow queries lack scope.
- Respect confidence provenance (`EXTRACTED`, `INFERRED`, `AMBIGUOUS`) and check `LESSONS.md` / work memory if present.

### Step 3 — Narrow Context
Use graph results (`source_file`, `source_location`, edge relations, community bridges) to build a **minimal target file set**:
- Inspect only files and line ranges directly implicated by the task and dependency path.
- Avoid enumerating or reading entire directories or unrelated sibling files.

### Step 4 — Selective Source Verification (Mandatory)
**Graph output is an index and navigation aid, never an unquestionable substitute for source code.**
- Before making design claims or editing code, read the actual source code (`source_file` + surrounding callers/tests) of the narrowed targets.
- Verify signatures, control flow, edge cases, and error handling directly in source—especially for `INFERRED` or `AMBIGUOUS` edges, dynamic dispatch, reflection, or config-driven wiring that AST extraction can miss.

### Step 5 — Impact Analysis
Before mutating code:
1. Run blast-radius analysis (`affected` MCP/module or reverse dependency trace over `calls`, `imports`, `defines`, `inherits`, `implements`, `dynamic_import`, `re_exports`).
2. Check for bypasses (code doing a hub's job without a direct edge) and tests/configs/exports referencing touched symbols.
3. Determine the **smallest safe change scope** under Module P (`LITE`/`FULL`/`ULTRA`).

### Step 6 — Update Intelligence
After meaningful code edits:
- Determine whether `graphify-out/graph.json` is now stale relative to modified files (`manifest.json` / file mtimes / git diff).
- When `graphify update .` (AST-only, zero LLM cost) or incremental rebuild is supported, refresh the graph so subsequent queries and verification steps do not rely on stale structure.
- If incremental AST rebuild is unavailable in the environment (e.g., missing `tree-sitter`), explicitly record that the on-disk graph predates the final edit and verify downstream impact directly from source.

---

## 3. Eight-Principle Token-Efficiency & Context Policy

1. **Targeted graph queries over broad file enumeration**: Query symbols, neighbors, and paths first when a graph exists.
2. **Symbol and dependency retrieval over full-file reading**: Pull scoped subgraphs with explicit `--budget` caps before opening files.
3. **Complete-file reads only when required for correctness**: Read full target files/blocks when editing or verifying invariants; never reconstruct or overwrite from truncated output.
4. **No redundant re-reading of unchanged files**: Track verified `path:line` facts in Working Context Anchor.
5. **Reuse verified project knowledge within the active task**: Carry confirmed contracts and module maps across stages and compact delegation briefs.
6. **Distinguish structure from implementation truth**: Graph shows *where* relationships live; source code proves *how* behavior executes.
7. **Cap graph output size**: Use `--budget` and focused queries rather than dumping `GRAPH_REPORT.md` or full JSON graphs into context.
8. **Never sacrifice correctness for token savings**: If graph coverage is partial, stale, or ambiguous, verify directly in source.

---

## 4. Six-Layer Context Architecture

Separate active context into distinct layers loaded strictly on demand:
1. **Core instructions**: Always-loaded `SKILL.md` spine (GPO, safeguards, routing, Module P/Q).
2. **Specialized methodology references**: On-demand `./references/*.md` triggered by task signals.
3. **Project-level knowledge**: Architecture docs, design tokens (`MASTER.md`), manifests, verified conventions.
4. **Graph-derived structural context**: Scoped subgraphs, god nodes, shortest paths, `affected` blast-radius lists.
5. **Actual source code context**: Selectively read target files, callers, and tests.
6. **Execution & verification evidence**: Command outputs, test/lint results, diffs, browser verification state.

When delegating at Stage 9, forward **distilled findings + verified `source_file:line` pointers + graph impact summaries + ownership boundaries**, never raw bulk repository context.

---

## 5. Staleness & Unavailable Fallback Behavior

- **When Graphify is unavailable** (no CLI, no MCP server, no `graphify-out/graph.json`, or missing runtime deps):
  1. Do **not** block task execution.
  2. Fall back cleanly to native targeted search (`filesystem_access` symbol/pattern search) + existing project docs + selective file reads.
  3. Report transparently in verification/notes that Graphify acceleration was unavailable (and exact reason if probed, e.g., missing index or `tree-sitter` dependency).
- **When the graph is stale or incomplete**:
  1. Detect staleness via `manifest.json` hash/mtime drift, modified files newer than `graph.json`, or `GRAPH HEALTH WARNING` diagnostics.
  2. Refresh incrementally (`update <project>`) when supported. If refresh fails (missing deps/reconcile/cache error), **do not treat the existing graph as current**: report the failure, retry with `update --force` only when a safe full rebuild is appropriate, otherwise mark graph stale/unavailable and fall back to direct source inspection.
  3. If not refreshable, treat stale regions as untrusted hints and verify all critical callers/edges directly in source.
- **Measurement discipline**: Evaluate graph value via files inspected, files fully read, symbol queries run, estimated exploration input tokens, architecture discovery time, dependency accuracy, missed files, and regression rate—never by tool-call count alone.
