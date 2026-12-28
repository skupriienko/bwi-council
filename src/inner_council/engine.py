"""Deterministic engine for Inner Council, Values Compass, Alchemy, Geodesic & Catalyst."""

from __future__ import annotations

import hashlib
import json
import math
from collections import deque
from typing import Any

from .models import (
    ArchetypeVote,
    CompassResolution,
    CouncilVerdict,
    GeodesicResult,
    IdeaSpark,
    NarrativeArc,
)

DEFAULT_CONCEPT_GRAPH: dict[str, tuple[str, ...]] = {
    "biology": ("evolution", "swarm_intelligence", "thermodynamics"),
    "evolution": ("genetic_algorithms", "fitness_landscapes"),
    "swarm_intelligence": ("stigmergy", "distributed_systems"),
    "thermodynamics": ("entropy", "information_theory"),
    "information_theory": ("error_correction", "distributed_systems"),
    "distributed_systems": ("consensus", "cryptography", "swarm_intelligence"),
    "consensus": ("game_theory", "byzantine_fault_tolerance"),
    "cryptography": ("zero_knowledge", "consensus"),
    "game_theory": ("mechanism_design", "economics"),
    "economics": ("auction_theory", "mechanism_design"),
}

INVENTIVE_PRINCIPLES: tuple[str, ...] = (
    "Segmentation",
    "Asymmetry",
    "Inversion",
    "Spheroidality",
    "Dynamization",
    "Equipotentiality",
    "Self-Service",
    "Copying",
    "Phase Transitions",
    "Composite Materials",
)

SYNTHESIS_OPERATORS: tuple[str, ...] = (
    "Ideal Final Result (IFR)",
    "Contradiction Matrix",
    "Scale-Up / Scale-Down",
    "Time-Shift Pre-Action",
    "Cross-Domain Isomorphism",
    "Boundary Inversion",
    "Minimalist Subtraction",
    "Recursive Feedback Loop",
)


def _sha256_canonical(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def run_inner_council(
    dilemma: str,
    custom_weights: dict[str, float] | None = None,
) -> CouncilVerdict:
    """Simulate Inner Council (#14) multi-archetype boardroom debate."""
    text = dilemma.strip()
    lower = text.lower()
    weights = custom_weights or {
        "Architect": 0.25,
        "Skeptic": 0.20,
        "Pragmatist": 0.25,
        "Custodian": 0.15,
        "Visionary": 0.15,
    }

    risky = any(k in lower for k in ("force", "skip", "delete", "unsafe", "untested"))
    high_leverage = any(k in lower for k in ("migrate", "automate", "modular", "verify", "rust"))

    votes: list[ArchetypeVote] = [
        ArchetypeVote(
            "Architect",
            "reject" if risky else "approve",
            float(weights.get("Architect", 0.25)),
            "Structural invariants must hold before scaling.",
        ),
        ArchetypeVote(
            "Skeptic",
            "reject" if risky or not high_leverage else "conditional",
            float(weights.get("Skeptic", 0.20)),
            "Demand falsifiable evidence and rollback paths.",
        ),
        ArchetypeVote(
            "Pragmatist",
            "approve" if not risky else "reject",
            float(weights.get("Pragmatist", 0.25)),
            "Favor incremental delivery with measurable ROI.",
        ),
        ArchetypeVote(
            "Custodian",
            "reject" if risky else "approve",
            float(weights.get("Custodian", 0.15)),
            "Preserve security, compliance, and auditability.",
        ),
        ArchetypeVote(
            "Visionary",
            "approve" if high_leverage or not risky else "conditional",
            float(weights.get("Visionary", 0.15)),
            "Seek compounding long-term optionality.",
        ),
    ]

    approve_weight = sum(v.weight for v in votes if v.stance == "approve")
    total_weight = sum(v.weight for v in votes) or 1.0
    confidence = approve_weight / total_weight
    if confidence >= 0.65:
        stance = "proceed"
    elif confidence >= 0.40:
        stance = "proceed_with_guards"
    else:
        stance = "hold_and_revise"

    receipt = _sha256_canonical(
        {
            "dilemma": text,
            "consensus_stance": stance,
            "confidence": round(confidence, 4),
            "votes": [v.to_dict() for v in votes],
        }
    )
    return CouncilVerdict(
        dilemma=text,
        consensus_stance=stance,
        confidence=confidence,
        votes=tuple(votes),
        receipt_sha256=receipt,
    )


def resolve_values_compass(
    speed: float,
    rigor: float,
    autonomy: float,
    safety: float,
) -> CompassResolution:
    """Resolve Values Compass (#15) trade-off via cosine alignment to cardinal vectors."""
    vec = {
        "speed": max(0.0, min(1.0, speed)),
        "rigor": max(0.0, min(1.0, rigor)),
        "autonomy": max(0.0, min(1.0, autonomy)),
        "safety": max(0.0, min(1.0, safety)),
    }
    cardinals: dict[str, tuple[float, float, float, float]] = {
        "North_Rigorous_Safety": (0.2, 1.0, 0.3, 1.0),
        "East_Rapid_Exploration": (1.0, 0.3, 0.9, 0.3),
        "South_Balanced_Craft": (0.6, 0.8, 0.6, 0.8),
        "West_Autonomous_Execution": (0.8, 0.5, 1.0, 0.5),
    }

    v_tuple = (vec["speed"], vec["rigor"], vec["autonomy"], vec["safety"])
    v_norm = math.sqrt(sum(x * x for x in v_tuple)) or 1.0

    best_dir = "South_Balanced_Craft"
    best_sim = -1.0
    for name, c_tuple in cardinals.items():
        c_norm = math.sqrt(sum(x * x for x in c_tuple)) or 1.0
        dot = sum(a * b for a, b in zip(v_tuple, c_tuple, strict=True))
        sim = dot / (v_norm * c_norm)
        if sim > best_sim:
            best_sim = sim
            best_dir = name

    rec = f"Align execution policy with {best_dir} (cosine={best_sim:.3f})"
    return CompassResolution(
        cardinal_direction=best_dir,
        alignment_score=max(0.0, min(1.0, best_sim)),
        vector=vec,
        recommendation=rec,
    )


def transform_narrative_alchemy(hero: str, obstacle: str) -> NarrativeArc:
    """Transform hero and obstacle into a 5-act Narrative Alchemy (#16) arc."""
    h = hero.strip() or "Builder"
    o = obstacle.strip() or "Systemic Complexity"
    acts = (
        f"1. Call to Order: {h} confronts {o} at the boundary of existing capability.",
        f"2. Descent & Constraint: {h} isolates the root contradiction inside {o}.",
        f"3. Alchemical Crucible: {h} inverts {o} into a falsifiable invariant.",
        f"4. Proof of Return: {h} validates the transformed system under adversarial load.",
        f"5. Elixir Shared: {h} codifies the reusable pattern from {o} for the ecosystem.",
    )
    elixir = f"Transformed '{o}' into a deterministic, repeatable capability for {h}."
    return NarrativeArc(hero=h, obstacle=o, acts=acts, elixir=elixir)


def find_geodesic_path(
    source: str,
    target: str,
    graph: dict[str, tuple[str, ...]] | None = None,
) -> GeodesicResult:
    """Find shortest conceptual path between distant domains using BFS."""
    adj = graph or DEFAULT_CONCEPT_GRAPH
    src = source.strip().lower()
    dst = target.strip().lower()
    if src == dst:
        return GeodesicResult(src, dst, found=True, hops=0, path=(src,))

    queue: deque[list[str]] = deque([[src]])
    visited: set[str] = {src}
    while queue:
        path = queue.popleft()
        node = path[-1]
        for neighbor in adj.get(node, ()):
            nb = neighbor.lower()
            if nb == dst:
                full = tuple([*path, nb])
                return GeodesicResult(src, dst, found=True, hops=len(full) - 1, path=full)
            if nb not in visited:
                visited.add(nb)
                queue.append([*path, nb])

    return GeodesicResult(src, dst, found=False, hops=-1, path=())


def spark_idea_catalyst(domain: str, seed: int = 0) -> IdeaSpark:
    """Generate deterministic Idea Catalyst (#17) combinatorial synthesis spark."""
    clean_domain = domain.strip() or "systems_engineering"
    digest = hashlib.sha256(f"{clean_domain}:{seed}".encode()).digest()
    principle_idx = int.from_bytes(digest[:4], "big") % len(INVENTIVE_PRINCIPLES)
    operator_idx = int.from_bytes(digest[4:8], "big") % len(SYNTHESIS_OPERATORS)
    principle = INVENTIVE_PRINCIPLES[principle_idx]
    operator = SYNTHESIS_OPERATORS[operator_idx]
    prompt = (
        f"Apply inventive principle '{principle}' + synthesis operator '{operator}' "
        f"to '{clean_domain}' to eliminate the primary bottleneck "
        "without adding runtime complexity."
    )
    receipt = _sha256_canonical(
        {
            "domain": clean_domain,
            "seed": seed,
            "inventive_principle": principle,
            "synthesis_operator": operator,
        }
    )
    return IdeaSpark(
        domain=clean_domain,
        inventive_principle=principle,
        synthesis_operator=operator,
        synthesis_prompt=prompt,
        receipt_sha256=receipt,
    )
