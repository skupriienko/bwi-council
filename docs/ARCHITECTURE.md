# Architecture: `inner-council` (v0.1.2)

`inner-council` replaces ad-hoc architectural brainstorming with repeatable, auditable **trade-off synthesis**. It is a zero-dependency Python (`>=3.11`) 5-in-1 suite combining an **Inner Council debate simulator**, **cosine Values Compass**, **Narrative Alchemy**, **Geodesic path finder**, and **Idea Catalyst**, exposed over CLI (`inner-council`) and Stdio MCP (`inner-council-mcp`).

## System Pipeline (ASCII Architecture)

```text
+-----------------------------------------------------------------------+
|  Entrypoints: CLI (`inner-council`) | MCP (`inner-council-mcp`) | SDK |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 1: Structured Proposal & Value-Vector Normalization            |
|  - Parses options, criteria, narrative framing, and value weights     |
|  - Zero runtime dependencies (`dependencies = []`, stdlib only)       |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 2: 5-in-1 Synthesis Engine (`src/inner_council/`)              |
|    1. Inner Council     -> multi-archetype structured debate          |
|    2. Values Compass    -> cosine similarity alignment scoring        |
|    3. Narrative Alchemy -> reframing & externalizing trade-off scripts|
|    4. Geodesic Finder   -> minimal-friction path across constraints   |
|    5. Idea Catalyst     -> divergent option generation                |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 3: Auditable Synthesis Report (Deterministic JSON / CLI)       |
|  - Zero-egress local execution; reproducible across identical inputs  |
+-----------------------------------------------------------------------+
```

## Module Layout & Real Symbols

| Module Path | Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/inner_council/cli.py` | CLI entrypoint (`inner-council`) | `main()` — invokes 5-in-1 debate, compass, narrative, geodesic, catalyst |
| `src/inner_council/mcp_server.py` | Stdio MCP server (`inner-council-mcp`) | `main()` — JSON-RPC 2.0 agent tool interface |
| `src/inner_council/py.typed` | PEP 561 typing marker | Full `mypy --strict` coverage (`python_version = "3.11"`) |

## Core Correctness Invariants

1. **Deterministic Repeatability:** Unlike stochastic LLM roleplay chats, identical proposal inputs and value vectors yield identical council evaluations, cosine scores, and geodesic paths.
2. **Cosine Values Compass Normalization:** Safely handles zero-norm value vectors without `ZeroDivisionError` or `NaN` propagation.
3. **Zero Runtime Dependencies:** `dependencies = []` in `pyproject.toml`; pure Python `>=3.11` stdlib.
4. **Zero-Egress Privacy:** Sensitive architectural trade-offs and internal strategy reflections remain strictly local.
5. **Non-Clinical Boundary:** Models decision-support archetypes, not psychological diagnosis or therapy.
6. **Strict Typing & Lint:** `mypy --strict` (`python_version = "3.11"`) and `ruff` (`line-length = 100`, rules `E, F, I, UP, B, SIM`).

## End-to-End Execution Flow

1. **Input:** Receive proposal options, constraints, narrative text, or value-weight vectors via CLI or `inner-council-mcp`.
2. **Inner Council Debate:** Score each option through distinct archetype lenses (e.g., risk, pragmatism, long-term leverage, creativity).
3. **Values Compass:** Compute cosine alignment between candidate options and stated priority vectors.
4. **Narrative Alchemy & Idea Catalyst:** Reframe limiting problem statements and emit divergent synthesis options.
5. **Geodesic Path:** Trace the lowest-friction transition path across trade-off states.
6. **Output:** Return deterministic JSON or human-readable summary with clean CI exit code.

## Typing, Quality & Verification Gates

- **Type Checking:** `mypy --strict` (`python_version = "3.11"`, `warn_return_any = true`, `warn_unused_configs = true`).
- **Linting & Style:** `ruff` (`line-length = 100`, `target-version = "py311"`, rules `E, F, I, UP, B, SIM`).
- **Testing Matrix:** `pytest -q` over `tests/`.
- **Compatibility:** Python 3.11 and 3.12. Apache-2.0 licensed.

## Performance & Resource Profile

| Engine Component | Complexity | Memory Profile | Network Egress |
| :--- | :---: | :---: | :---: |
| Inner Council debate | `O(a * o)` archetypes × options | Constant / bounded | None (0 bytes) |
| Cosine Values Compass | `O(d)` dimensions | Constant | None (0 bytes) |
| Narrative Alchemy | `O(n)` text length | Linear | None (0 bytes) |
| Geodesic path finder | Graph traversal | Bounded | None (0 bytes) |
| Idea Catalyst | Bounded combinatorics | Constant | None (0 bytes) |

## AIAG-VDA FMEA (Failure Modes & Effects Analysis)

| # | Failure Mode | Effect | S | O | D | RPN | Mitigation |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Zero-norm vector in Values Compass | `ZeroDivisionError` / `NaN` | 7 | 3 | 2 | 42 | Guard vector norm before cosine division |
| 2 | Empty proposal options list | Undefined debate outcome | 6 | 3 | 2 | 36 | Explicit precondition check with clean error |
| 3 | Misuse as clinical therapy tool | Unsafe expectations | 9 | 2 | 2 | 36 | Explicit `When NOT to Use` disclaimer |
| 4 | Unbalanced archetype weighting | Skewed trade-off score | 5 | 3 | 3 | 45 | Deterministic normalized weight reporting |
| 5 | Disconnected geodesic state graph | Missing path result | 4 | 3 | 2 | 24 | Return explicit unreachable status |
| 6 | Malformed JSON payload via MCP | Unhandled parse error | 5 | 3 | 2 | 30 | Strict JSON-RPC 2.0 validation |
| 7 | Non-UTF-8 input file | Decode exception | 4 | 3 | 2 | 24 | Explicit UTF-8 boundary check |

## Security & Operational Boundaries

- **Air-Gapped Ready:** Zero external API keys, LLM calls, or network telemetry.
- **No Persistent PII:** Stateless local execution unless the caller saves output.
- **Non-Goals:** `inner-council` is not a clinical Internal Family Systems (IFS) therapy chatbot, not a neural generative brainstormer, and not an enterprise OKR dashboard.

## Interactive Showcase & Integration
- Live browser lab showcase: `https://skupriienko.github.io/#ai-lab`
- Console scripts: `inner-council` and `inner-council-mcp`.
- Packaging: PEP 517/621 via `setuptools>=75.0.0`, Apache-2.0 licensed.

## 5-in-1 Capability Summary
- **Inner Council:** Structured multi-perspective trade-off debate.
- **Values Compass:** Cosine alignment against explicit priority vectors.
- **Narrative Alchemy:** Reframing stuck architectural or strategic narratives.
- **Geodesic Path Finder:** Shortest low-friction route across decision constraints.
- **Idea Catalyst:** Deterministic divergent synthesis prompts.
- **Zero Egress:** Safe for confidential strategy docs and architecture reviews.

## Determinism & Packaging Notes
- Identical inputs produce identical JSON output across repeated runs.
- Built with `setuptools>=75.0.0`, Apache-2.0 licensed.
- Zero external runtime dependencies (`dependencies = []`).
- Full `mypy --strict` coverage via `src/inner_council/py.typed`.
