# inner-council

[![CI](https://github.com/skupriienko/inner-council/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/inner-council/actions/workflows/ci.yml) ![Version v0.1.2](https://img.shields.io/badge/version-v0.1.2-blue.svg) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)


`inner-council` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem: Ad-Hoc, Unrepeatable Trade-Off Brainstorming

Replace ad-hoc architectural brainstorming with repeatable, auditable trade-off synthesis: 5-in-1 Inner Council debate simulator, cosine Values Compass, Narrative Alchemy, Geodesic path finder, and Idea Catalyst.

## Installation

```bash
pip install -e .
```

## Quickstart

Run the verified quickstart script:

```bash
python examples/quickstart.py
inner-council --help
```

```python
"""Quickstart example for inner-council."""

from inner_council import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)

verdict = run_inner_council("Migrate monolith to modular services before Q3")
assert verdict.votes

compass = resolve_values_compass(speed=0.7, rigor=0.9, autonomy=0.6, safety=0.8)
assert compass.cardinal_direction

arc = transform_narrative_alchemy("Platform Team", "legacy schema lock-in")
assert len(arc.acts) == 5

geo = find_geodesic_path("biology", "distributed-systems")
assert isinstance(geo.found, bool)

spark = spark_idea_catalyst("observability", seed=42)
assert spark.synthesis_prompt
print("inner-council quickstart OK:", verdict.consensus_stance)
```

## Technical Architecture & Specialist Reference

See [docs/spec.md](docs/spec.md) for the full specification.

| Component | Responsibility |
| :--- | :--- |
| `engine.py` | `run_inner_council`, `resolve_values_compass`, `transform_narrative_alchemy`, `find_geodesic_path`, `spark_idea_catalyst`. |
| `models.py` | Typed dataclasses (`CouncilVerdict`, `ArchetypeVote`, `CompassResolution`, `NarrativeArc`, `GeodesicResult`, `IdeaSpark`). |
| `license_guard.py` | Offline HMAC-SHA256 enterprise/community license evaluator (`check_license_status`). |
| `cli.py` & `mcp_server.py` | CLI (`council`, `compass`, `alchemy`, `geodesic`, `catalyst`, `license`) and MCP server. |

- **CLI subcommands:** `council`, `compass`, `alchemy`, `geodesic`, `catalyst`, `license`
- **MCP server:** `inner-council-mcp` (stdio JSON-RPC 2.0)

## Competitive Comparison Matrix


| Capability | `inner-council` | `ifschat` / `ifs-navigator` | `Satori` | `cottage-commons` |
| :--- | :---: | :---: | :---: | :---: |
| Deterministic Offline Execution | Yes (100%) | No (LLM) | No (LLM) | No (LLM) |
| Cosine Values Compass | Built-in | No | No | No |
| Geodesic Path Finder | Built-in | No | No | No |
| Stdio MCP Integration | Native | No | CLI/Chat | Experimental |
| Runtime Dependencies | `dependencies = []` | LLM frontend | LLM + SQLite | Multi-agent |


## When NOT to Use

- You want an open-ended LLM chat assistant or external knowledge-graph query engine.
- You need live multi-user voting or persistent database storage.
- Your decision requires quantitative financial/Monte-Carlo modeling.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/
