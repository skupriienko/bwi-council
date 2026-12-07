"""Mutation tests verifying stance flips, compass shifts, and disconnected graphs."""

from __future__ import annotations

from bwi_council_compass_alchemy.engine import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
)


def test_mutation_risky_dilemma_triggers_hold_and_revise() -> None:
    v = run_inner_council("Force delete untested production tables and skip checks")
    assert v.consensus_stance == "hold_and_revise"
    assert v.confidence < 0.4


def test_mutation_compass_shifts_to_east_for_speed_autonomy() -> None:
    res = resolve_values_compass(speed=1.0, rigor=0.2, autonomy=0.95, safety=0.2)
    assert res.cardinal_direction == "East_Rapid_Exploration"


def test_mutation_disconnected_geodesic_returns_not_found() -> None:
    g = find_geodesic_path("biology", "nonexistent_domain")
    assert g.found is False
    assert g.hops == -1
    assert g.path == ()


def test_mutation_different_catalyst_seeds_produce_distinct_receipts() -> None:
    s1 = spark_idea_catalyst("storage", seed=1)
    s2 = spark_idea_catalyst("storage", seed=2)
    assert s1.receipt_sha256 != s2.receipt_sha256
