"""Unit tests for Inner Council, Values Compass, Alchemy, Geodesic & Catalyst."""

from __future__ import annotations

from bwi_council_compass_alchemy.engine import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)


def test_inner_council_verdict() -> None:
    verdict = run_inner_council("Migrate core to modular verified Rust")
    assert verdict.consensus_stance == "proceed"
    assert len(verdict.votes) == 5
    assert len(verdict.receipt_sha256) == 64


def test_values_compass_resolution() -> None:
    res = resolve_values_compass(speed=0.2, rigor=1.0, autonomy=0.3, safety=1.0)
    assert res.cardinal_direction == "North_Rigorous_Safety"
    assert res.alignment_score > 0.99


def test_narrative_alchemy_5_acts() -> None:
    arc = transform_narrative_alchemy("Platform Team", "Zero-downtime migration")
    assert len(arc.acts) == 5
    assert "Platform Team" in arc.elixir


def test_geodesic_shortest_path_and_catalyst() -> None:
    g = find_geodesic_path("biology", "cryptography")
    assert g.found is True
    assert g.hops >= 2
    assert g.path[0] == "biology"
    assert g.path[-1] == "cryptography"

    spark = spark_idea_catalyst("indexing", seed=7)
    assert len(spark.receipt_sha256) == 64
    assert "indexing" in spark.synthesis_prompt
