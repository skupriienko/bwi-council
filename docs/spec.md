# inner-council Technical Specification

**Version:** `0.1.2`  
**License:** `Apache-2.0`  
**Package:** `inner_council`

## 1. Problem & Scope

Replace ad-hoc architectural brainstorming with repeatable, auditable trade-off synthesis: 5-in-1 Inner Council debate simulator, cosine Values Compass, Narrative Alchemy, Geodesic path finder, and Idea Catalyst.

## 2. Module Architecture

- **`engine.py`**: `run_inner_council`, `resolve_values_compass`, `transform_narrative_alchemy`, `find_geodesic_path`, `spark_idea_catalyst`.
- **`models.py`**: Typed dataclasses (`CouncilVerdict`, `ArchetypeVote`, `CompassResolution`, `NarrativeArc`, `GeodesicResult`, `IdeaSpark`).
- **`license_guard.py`**: Offline HMAC-SHA256 enterprise/community license evaluator (`check_license_status`).
- **`cli.py` & `mcp_server.py`**: CLI (`council`, `compass`, `alchemy`, `geodesic`, `catalyst`, `license`) and MCP server.

## 3. CLI & MCP Interface

- **CLI binary:** `inner-council` (subcommands: `council`, `compass`, `alchemy`, `geodesic`, `catalyst`, `license`)
- **MCP server:** `inner-council-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
