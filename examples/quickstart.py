"""Quickstart example for inner-council."""

from inner_council import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)

verdict = run_inner_council("Migrate monolith to modular services before Q3")
assert verdict.votes  # noqa: S101

compass = resolve_values_compass(speed=0.7, rigor=0.9, autonomy=0.6, safety=0.8)
assert compass.cardinal_direction  # noqa: S101

arc = transform_narrative_alchemy("Platform Team", "legacy schema lock-in")
assert len(arc.acts) == 5  # noqa: S101

geo = find_geodesic_path("biology", "distributed-systems")
assert isinstance(geo.found, bool)  # noqa: S101

spark = spark_idea_catalyst("observability", seed=42)
assert spark.synthesis_prompt  # noqa: S101
print("inner-council quickstart OK:", verdict.consensus_stance)
