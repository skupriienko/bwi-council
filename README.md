# bwi-council-compass-alchemy

[![CI](https://github.com/skupriienko/bwi-council-compass-alchemy/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/bwi-council-compass-alchemy/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg)
![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-green.svg)
[![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

> Zero-dependency 5-in-1 structured ideation & alignment engine: Inner Council, Values Compass, Narrative Alchemy, Geodesic Concept Path, and Idea Catalyst.

## Why It Exists

Complex architectural and product trade-offs benefit from structured multi-perspective debate, explicit value-vector alignment, and systematic combinatorial synthesis rather than ad-hoc brainstorming. `bwi-council-compass-alchemy` packages five deterministic reasoning engines into one zero-dependency CLI and MCP server.

## First-Principles Architecture

- **`engine.py` & `models.py`**:
  - `run_inner_council` — Multi-archetype boardroom debate simulator (`Architect`, `Skeptic`, `Pragmatist`, `Custodian`, `Visionary`).
  - `resolve_values_compass` — Trade-off cardinal vector resolver using cosine alignment.
  - `transform_narrative_alchemy` — 5-act hero/obstacle story-arc transformer.
  - `find_geodesic_path` — Shortest conceptual path finder between distant domains.
  - `spark_idea_catalyst` — Deterministic TRIZ-inspired combinatorial spark generator.
- **`cli.py` & `mcp_server.py`**: 6 CLI subcommands (`council`, `compass`, `alchemy`, `geodesic`, `catalyst`, `license`) and 6 MCP tools.

## Installation

```bash
pip install "git+https://github.com/skupriienko/bwi-council-compass-alchemy.git"
```

## CLI Quickstart

```bash
bwi-council-compass-alchemy council --dilemma "Adopt Rust core for hot path"
bwi-council-compass-alchemy geodesic --source "compiler" --target "immunology"
bwi-council-compass-alchemy catalyst --domain "distributed-systems"
```

## Python API Quickstart

```python
from bwi_council_compass_alchemy import find_geodesic_path, run_inner_council

debate = run_inner_council("Adopt Rust core for hot path")
path = find_geodesic_path("compiler", "immunology")
```

## MCP Server Configuration

Add `bwi-council-compass-alchemy-mcp` (`protocolVersion: 2026-07-28`) to any stdio-compatible MCP client:

```json
{
  "mcpServers": {
    "bwi-council-compass-alchemy": {
      "command": "bwi-council-compass-alchemy-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** for open-source and **Community Seed** use (free for organizations with `<200` employees and `<$10M` annual revenue). See [`LICENSE`](LICENSE) and [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md) for commercial SLA and enterprise licensing terms.
