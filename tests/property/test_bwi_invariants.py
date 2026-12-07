"""Property-based invariant tests for cosine bounds, BFS shortest paths, and determinism."""

from __future__ import annotations

import random

from bwi_council_compass_alchemy.engine import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
)


def test_property_compass_alignment_bounded_0_to_1() -> None:
    rng = random.Random(15)
    for _ in range(30):
        res = resolve_values_compass(
            rng.uniform(0.0, 1.0),
            rng.uniform(0.0, 1.0),
            rng.uniform(0.0, 1.0),
            rng.uniform(0.0, 1.0),
        )
        assert 0.0 <= res.alignment_score <= 1.0


def test_property_geodesic_identity_is_zero_hops() -> None:
    for node in ("biology", "distributed_systems", "economics"):
        g = find_geodesic_path(node, node)
        assert g.found is True
        assert g.hops == 0
        assert g.path == (node,)


def test_property_council_and_catalyst_determinism() -> None:
    v1 = run_inner_council("Automate compliance checks")
    v2 = run_inner_council("Automate compliance checks")
    assert v1.receipt_sha256 == v2.receipt_sha256

    s1 = spark_idea_catalyst("compiler", seed=99)
    s2 = spark_idea_catalyst("compiler", seed=99)
    assert s1.receipt_sha256 == s2.receipt_sha256
