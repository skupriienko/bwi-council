"""CLI entrypoint for bwi-council-compass-alchemy."""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence

from .engine import (
    find_geodesic_path,
    resolve_values_compass,
    run_inner_council,
    spark_idea_catalyst,
    transform_narrative_alchemy,
)
from .license_guard import check_license_status


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bwi-council-compass-alchemy",
        description="5 BWI Card Decks: Inner Council, Compass, Alchemy, Geodesic & Catalyst",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_co = sub.add_parser("council", help="Run Inner Council (#14) debate")
    p_co.add_argument("--dilemma", required=True)

    p_cm = sub.add_parser("compass", help="Resolve Values Compass (#15) trade-off")
    p_cm.add_argument("--speed", type=float, required=True)
    p_cm.add_argument("--rigor", type=float, required=True)
    p_cm.add_argument("--autonomy", type=float, required=True)
    p_cm.add_argument("--safety", type=float, required=True)

    p_al = sub.add_parser("alchemy", help="Transform via Narrative Alchemy (#16)")
    p_al.add_argument("--hero", required=True)
    p_al.add_argument("--obstacle", required=True)

    p_ge = sub.add_parser("geodesic", help="Find shortest conceptual path")
    p_ge.add_argument("--source", required=True)
    p_ge.add_argument("--target", required=True)

    p_ca = sub.add_parser("catalyst", help="Spark Idea Catalyst (#17)")
    p_ca.add_argument("--domain", required=True)
    p_ca.add_argument("--seed", type=int, default=0)

    p_lic = sub.add_parser("license", help="Check offline commercial/community license status")
    p_lic.add_argument("--license-key", default=None)
    p_lic.add_argument("--employees", type=int, default=None)
    p_lic.add_argument("--arr-usd", type=int, default=None)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run CLI and return POSIX exit code."""
    parser = _build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "council":
        print(json.dumps(run_inner_council(args.dilemma).to_dict(), indent=2))
        return 0
    if args.command == "compass":
        res = resolve_values_compass(args.speed, args.rigor, args.autonomy, args.safety)
        print(json.dumps(res.to_dict(), indent=2))
        return 0
    if args.command == "alchemy":
        print(json.dumps(transform_narrative_alchemy(args.hero, args.obstacle).to_dict(), indent=2))
        return 0
    if args.command == "geodesic":
        g = find_geodesic_path(args.source, args.target)
        print(json.dumps(g.to_dict(), indent=2))
        return 0 if g.found else 1
    if args.command == "catalyst":
        print(json.dumps(spark_idea_catalyst(args.domain, seed=args.seed).to_dict(), indent=2))
        return 0
    if args.command == "license":
        lic = check_license_status(
            license_key=args.license_key,
            employees=args.employees,
            arr_usd=args.arr_usd,
        )
        print(json.dumps(lic.to_dict(), indent=2))
        return 0 if lic.licensed else 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
