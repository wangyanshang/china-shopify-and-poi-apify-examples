"""Monitor U.S. Federal Register rules and PyPI package releases in one script.

Uses the two lightweight (256 MB, zero-auth public API) `edgy_dock` Apify Actors:
- edgy_dock/federal-register-rule-monitor
- edgy_dock/pypi-release-intelligence

Requirements:
    pip install apify-client
    export APIFY_TOKEN="<YOUR_APIFY_TOKEN>"

Examples:
    python examples/monitor_us_rules_and_pypi.py --dry-run
    python examples/monitor_us_rules_and_pypi.py --days-back 14 --keyword "artificial intelligence" --packages fastapi,httpx,pydantic
    python examples/monitor_us_rules_and_pypi.py --agency environmental-protection-agency --output compliance_and_pypi.json
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sys
from typing import Any

FEDERAL_REGISTER_ACTOR = "edgy_dock/federal-register-rule-monitor"
PYPI_ACTOR = "edgy_dock/pypi-release-intelligence"


def build_federal_register_input(
    *,
    days_back: int,
    keyword: str,
    agency_slugs: list[str],
    document_types: list[str],
    max_items: int,
) -> dict[str, Any]:
    """Build input matching edgy_dock/federal-register-rule-monitor INPUT_SCHEMA.json."""
    today_utc = datetime.now(timezone.utc).date()
    start_date = today_utc - timedelta(days=max(1, min(days_back, 366)))
    payload: dict[str, Any] = {
        "fromDate": start_date.isoformat(),
        "toDate": today_utc.isoformat(),
        "documentTypes": document_types,
        "maxItems": max(1, min(max_items, 300)),
    }
    if keyword.strip():
        payload["keyword"] = keyword.strip()[:150]
    if agency_slugs:
        payload["agencySlugs"] = agency_slugs[:10]
    return payload


def build_pypi_input(
    *,
    packages: list[str],
    max_per_package: int,
    include_prereleases: bool,
) -> dict[str, Any]:
    """Build input matching edgy_dock/pypi-release-intelligence INPUT_SCHEMA.json."""
    cleaned = [p.strip() for p in packages if p.strip()][:20]
    if not cleaned:
        cleaned = ["fastapi", "httpx", "pydantic"]
    return {
        "packages": cleaned,
        "maxPerPackage": max(1, min(max_per_package, 25)),
        "includePrereleases": bool(include_prereleases),
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run US Federal Register Rule Monitor and PyPI Release Intelligence on Apify."
    )
    parser.add_argument(
        "--skip-rules",
        action="store_true",
        help="Skip edgy_dock/federal-register-rule-monitor.",
    )
    parser.add_argument(
        "--skip-pypi",
        action="store_true",
        help="Skip edgy_dock/pypi-release-intelligence.",
    )
    parser.add_argument(
        "--days-back",
        type=int,
        default=14,
        help="Publication window in days for Federal Register search (default: 14, max: 366).",
    )
    parser.add_argument(
        "--keyword",
        default="",
        help="Optional full-text query for Federal Register documents.",
    )
    parser.add_argument(
        "--agency",
        action="append",
        default=[],
        help="Optional Federal Register agency slug (repeatable, e.g. environmental-protection-agency).",
    )
    parser.add_argument(
        "--doc-types",
        nargs="+",
        choices=("RULE", "PRORULE", "NOTICE", "PRESDOCU"),
        default=["RULE", "PRORULE"],
        help="Federal Register document classes (default: RULE PRORULE).",
    )
    parser.add_argument(
        "--max-rules",
        type=int,
        default=25,
        help="Maximum Federal Register rows returned (1-300, default: 25).",
    )
    parser.add_argument(
        "--packages",
        default="fastapi,httpx,pydantic",
        help="Comma-separated PyPI packages to track (1-20, default: fastapi,httpx,pydantic).",
    )
    parser.add_argument(
        "--max-per-package",
        type=int,
        default=5,
        help="Maximum recent releases per PyPI package (1-25, default: 5).",
    )
    parser.add_argument(
        "--include-prereleases",
        action="store_true",
        help="Include alpha/beta/rc/dev releases in PyPI output.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional JSON file path to save combined output.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned Actor inputs without calling Apify or spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.skip_rules and args.skip_pypi:
        print("Nothing to run: both --skip-rules and --skip-pypi were specified.", file=sys.stderr)
        return 2

    plan: dict[str, Any] = {}
    if not args.skip_rules:
        plan["federal_register"] = {
            "actor": FEDERAL_REGISTER_ACTOR,
            "input": build_federal_register_input(
                days_back=args.days_back,
                keyword=args.keyword,
                agency_slugs=args.agency,
                document_types=args.doc_types,
                max_items=args.max_rules,
            ),
        }
    if not args.skip_pypi:
        plan["pypi"] = {
            "actor": PYPI_ACTOR,
            "input": build_pypi_input(
                packages=args.packages.split(","),
                max_per_package=args.max_per_package,
                include_prereleases=args.include_prereleases,
            ),
        }

    if args.dry_run:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0

    token = os.getenv("APIFY_TOKEN", "").strip()
    if not token:
        print("Error: set APIFY_TOKEN in your environment before running.", file=sys.stderr)
        return 2

    from apify_client import ApifyClient

    client = ApifyClient(token)
    results: dict[str, Any] = {}

    if "federal_register" in plan:
        job = plan["federal_register"]
        run = client.actor(job["actor"]).call(run_input=job["input"])
        items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
        results["federal_register"] = {
            "actor": job["actor"],
            "run_id": run["id"],
            "count": len(items),
            "items": items,
        }
        print(f"[federal_register] run={run['id']} documents={len(items)}")
        for doc in items[:5]:
            agencies = ", ".join(doc.get("agencies") or [])
            close_note = f" | comments close {doc['commentsCloseOn']}" if doc.get("commentsCloseOn") else ""
            print(
                f"  - {doc.get('documentNumber')} [{doc.get('type')}] {doc.get('publicationDate')}{close_note}"
                f" — {doc.get('title')} ({agencies})"
            )

    if "pypi" in plan:
        job = plan["pypi"]
        run = client.actor(job["actor"]).call(run_input=job["input"])
        items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
        results["pypi"] = {
            "actor": job["actor"],
            "run_id": run["id"],
            "count": len(items),
            "items": items,
        }
        print(f"[pypi] run={run['id']} releases={len(items)}")
        for rel in items[:8]:
            yanked_flag = " [YANKED]" if rel.get("yanked") else ""
            cadence = rel.get("daysSincePreviousRelease")
            cadence_str = f"{cadence}d since prev" if cadence is not None else "initial"
            print(
                f"  - {rel.get('package')}=={rel.get('version')}{yanked_flag}"
                f" ({rel.get('firstUploadUtc')}, {cadence_str}, wheels={rel.get('wheelCount')})"
            )

    if args.output:
        args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved combined monitoring dataset to {args.output}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
