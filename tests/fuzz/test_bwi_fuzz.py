"""Fuzz tests for empty/extreme inputs and MCP 4 MiB payload guard."""

from __future__ import annotations

from bwi_council_compass_alchemy.engine import (
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)
from bwi_council_compass_alchemy.mcp_server import MAX_PAYLOAD_BYTES, handle_raw_line


def test_fuzz_empty_and_extreme_inputs_never_crash() -> None:
    assert len(run_inner_council("").votes) == 5
    assert resolve_values_compass(-5.0, 99.0, 0.0, 0.0).alignment_score >= 0.0
    assert len(transform_narrative_alchemy("", "").acts) == 5
    assert len(spark_idea_catalyst("", seed=-1).receipt_sha256) == 64


def test_fuzz_mcp_oversized_payload_guard() -> None:
    oversized = '{"jsonrpc":"2.0","id":1,"method":"ping","params":{"pad":"' + (
        "A" * (MAX_PAYLOAD_BYTES + 64)
    ) + '"}}'
    resp = handle_raw_line(oversized)
    assert resp is not None
    assert resp["error"]["code"] == -32600
