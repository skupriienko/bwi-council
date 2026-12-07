"""Consolidated 5 BWI Card Decks: Inner Council, Values Compass, Alchemy, Geodesic & Catalyst."""

from __future__ import annotations

from .engine import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)
from .license_guard import LicenseStatus, check_license_status, create_license_key
from .models import (
    ArchetypeVote,
    CompassResolution,
    CouncilVerdict,
    GeodesicResult,
    IdeaSpark,
    NarrativeArc,
)

__version__ = "0.1.0"

__all__ = [
    "ArchetypeVote",
    "CompassResolution",
    "CouncilVerdict",
    "GeodesicResult",
    "IdeaSpark",
    "LicenseStatus",
    "NarrativeArc",
    "__version__",
    "check_license_status",
    "create_license_key",
    "find_geodesic_path",
    "resolve_values_compass",
    "run_inner_council",
    "spark_idea_catalyst",
    "transform_narrative_alchemy",
]
