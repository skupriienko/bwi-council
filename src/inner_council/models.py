"""Data models for inner-council."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class ArchetypeVote:
    """Single Inner Council archetype vote and rationale."""

    archetype: str
    stance: str
    weight: float
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize archetype vote to dictionary."""
        return {
            "archetype": self.archetype,
            "stance": self.stance,
            "weight": self.weight,
            "rationale": self.rationale,
        }


@dataclass(frozen=True, slots=True)
class CouncilVerdict:
    """Inner Council (#14) multi-archetype boardroom debate result."""

    dilemma: str
    consensus_stance: str
    confidence: float
    votes: tuple[ArchetypeVote, ...] = field(default_factory=tuple)
    receipt_sha256: str = ""

    def to_dict(self) -> dict[str, Any]:
        """Serialize council verdict to dictionary."""
        return {
            "dilemma": self.dilemma,
            "consensus_stance": self.consensus_stance,
            "confidence": round(self.confidence, 4),
            "votes": [v.to_dict() for v in self.votes],
            "receipt_sha256": self.receipt_sha256,
        }


@dataclass(frozen=True, slots=True)
class CompassResolution:
    """Values Compass (#15) cardinal vector alignment result."""

    cardinal_direction: str
    alignment_score: float
    vector: dict[str, float]
    recommendation: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize compass resolution to dictionary."""
        return {
            "cardinal_direction": self.cardinal_direction,
            "alignment_score": round(self.alignment_score, 4),
            "vector": dict(self.vector),
            "recommendation": self.recommendation,
        }


@dataclass(frozen=True, slots=True)
class NarrativeArc:
    """Narrative Alchemy (#16) 5-act transformation arc."""

    hero: str
    obstacle: str
    acts: tuple[str, ...]
    elixir: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize narrative arc to dictionary."""
        return {
            "hero": self.hero,
            "obstacle": self.obstacle,
            "acts": list(self.acts),
            "elixir": self.elixir,
        }


@dataclass(frozen=True, slots=True)
class GeodesicResult:
    """Geodesic shortest conceptual path result."""

    source: str
    target: str
    found: bool
    hops: int
    path: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize geodesic path result to dictionary."""
        return {
            "source": self.source,
            "target": self.target,
            "found": self.found,
            "hops": self.hops,
            "path": list(self.path),
        }


@dataclass(frozen=True, slots=True)
class IdeaSpark:
    """Idea Catalyst (#17) combinatorial synthesis spark."""

    domain: str
    inventive_principle: str
    synthesis_operator: str
    synthesis_prompt: str
    receipt_sha256: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize idea spark to dictionary."""
        return {
            "domain": self.domain,
            "inventive_principle": self.inventive_principle,
            "synthesis_operator": self.synthesis_operator,
            "synthesis_prompt": self.synthesis_prompt,
            "receipt_sha256": self.receipt_sha256,
        }
