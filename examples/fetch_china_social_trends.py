"""Fetch China social trend snapshots across Xiaohongshu (RedNote), Douyin, and Weibo.

Uses the three gateway-backed `edgy_dock` Apify Actors:
- edgy_dock/xiaohongshu-rednote-scraper
- edgy_dock/douyin-tiktok-cn-scraper
- edgy_dock/weibo-scraper

Requirements:
    pip install apify-client
    export APIFY_TOKEN="<YOUR_APIFY_TOKEN>"

Optional environment variables (only needed if you want to pass your own session
cookie for deep detail/comment runs instead of default gateway-backed search):
    export XHS_COOKIE="..."
    export DOUYIN_COOKIE="..."
    export WEIBO_COOKIE="..."

Examples:
    python examples/fetch_china_social_trends.py --dry-run
    python examples/fetch_china_social_trends.py --platforms xhs weibo --max-items 10
    python examples/fetch_china_social_trends.py --xhs-keyword "护肤" --douyin-keyword "露营" --output trends.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

ACTORS = {
    "xhs": {
        "actor_id": "edgy_dock/xiaohongshu-rednote-scraper",
        "cookie_env": "XHS_COOKIE",
        "default_keyword": "护肤",
        "valid_sorts": ("general", "latest", "most_liked", "most_commented"),
    },
    "douyin": {
        "actor_id": "edgy_dock/douyin-tiktok-cn-scraper",
        "cookie_env": "DOUYIN_COOKIE",
        "default_keyword": "美食",
        "valid_sorts": ("general", "latest", "most_liked"),
    },
    "weibo": {
        "actor_id": "edgy_dock/weibo-scraper",
        "cookie_env": "WEIBO_COOKIE",
        "default_keyword": "科技",
        "valid_sorts": ("general", "latest", "hot", "most_reposted"),
    },
}


def build_run_input(
    platform: str,
    *,
    keywords: list[str],
    max_items: int,
    sort: str,
) -> dict[str, Any]:
    """Build a schema-validated Apify input object for the selected platform."""
    spec = ACTORS[platform]
    effective_sort = sort if sort in spec["valid_sorts"] else "general"
    payload: dict[str, Any] = {
        "searchKeywords": keywords,
        "sort": effective_sort,
        "maxItems": max_items,
    }
    if platform == "xhs":
        payload["noteType"] = "all"
    elif platform == "douyin":
        payload["searchType"] = "video"
    elif platform == "weibo":
        payload["postType"] = "all"

    cookie = os.getenv(spec["cookie_env"], "").strip()
    if cookie:
        payload["cookie"] = cookie
    return payload


def summarize_item(platform: str, item: dict[str, Any]) -> dict[str, Any]:
    """Normalize key engagement metrics across Xiaohongshu, Douyin, and Weibo."""
    if platform == "xhs":
        return {
            "platform": "xiaohongshu",
            "id": item.get("noteId", ""),
            "title": item.get("title", ""),
            "author": item.get("authorNickname", ""),
            "likes": item.get("likedCount", 0),
            "saves": item.get("collectedCount", 0),
            "comments": item.get("commentCount", 0),
            "url": item.get("noteUrl", ""),
        }
    if platform == "douyin":
        return {
            "platform": "douyin",
            "id": item.get("awemeId", ""),
            "title": item.get("title", ""),
            "author": item.get("authorNickname", ""),
            "likes": item.get("diggCount", 0),
            "plays": item.get("playCount", 0),
            "comments": item.get("commentCount", 0),
            "url": item.get("awemeUrl", ""),
        }
    return {
        "platform": "weibo",
        "id": item.get("postId", ""),
        "text": str(item.get("text", ""))[:140],
        "author": item.get("authorName", ""),
        "reposts": item.get("repostsCount", 0),
        "comments": item.get("commentsCount", 0),
        "likes": item.get("attitudesCount", 0),
        "url": item.get("postUrl", ""),
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch China social trends via edgy_dock Xiaohongshu, Douyin, and Weibo Apify Actors."
    )
    parser.add_argument(
        "--platforms",
        nargs="+",
        choices=("xhs", "douyin", "weibo"),
        default=["xhs", "douyin", "weibo"],
        help="Platforms to query (default: xhs douyin weibo).",
    )
    parser.add_argument(
        "--xhs-keyword",
        default=ACTORS["xhs"]["default_keyword"],
        help="Xiaohongshu (RedNote) search keyword (Chinese keywords return the richest results).",
    )
    parser.add_argument(
        "--douyin-keyword",
        default=ACTORS["douyin"]["default_keyword"],
        help="Douyin search keyword.",
    )
    parser.add_argument(
        "--weibo-keyword",
        default=ACTORS["weibo"]["default_keyword"],
        help="Weibo search keyword.",
    )
    parser.add_argument(
        "--sort",
        default="general",
        choices=("general", "latest", "most_liked", "hot", "most_commented", "most_reposted"),
        help="Sort order (falls back to 'general' if unsupported by a platform).",
    )
    parser.add_argument(
        "--max-items",
        type=int,
        default=10,
        help="Max dataset items per platform (default: 10).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional JSON file path to save combined results.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned Actor payloads without calling Apify or spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    keyword_map = {
        "xhs": [args.xhs_keyword],
        "douyin": [args.douyin_keyword],
        "weibo": [args.weibo_keyword],
    }

    plan = {
        platform: {
            "actor": ACTORS[platform]["actor_id"],
            "input": build_run_input(
                platform,
                keywords=keyword_map[platform],
                max_items=max(1, args.max_items),
                sort=args.sort,
            ),
        }
        for platform in args.platforms
    }

    if args.dry_run:
        redacted = json.loads(json.dumps(plan))
        for entry in redacted.values():
            if "cookie" in entry["input"]:
                entry["input"]["cookie"] = "<REDACTED_FROM_ENV>"
        print(json.dumps(redacted, ensure_ascii=False, indent=2))
        return 0

    token = os.getenv("APIFY_TOKEN", "").strip()
    if not token:
        print("Error: set APIFY_TOKEN in your environment before running.", file=sys.stderr)
        return 2

    from apify_client import ApifyClient

    client = ApifyClient(token)
    combined: dict[str, Any] = {}

    for platform, job in plan.items():
        run = client.actor(job["actor"]).call(run_input=job["input"])
        items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
        combined[platform] = {
            "actor": job["actor"],
            "run_id": run["id"],
            "count": len(items),
            "summary": [summarize_item(platform, item) for item in items],
            "raw_items": items,
        }
        print(f"[{platform}] actor={job['actor']} run={run['id']} items={len(items)}")

    if args.output:
        args.output.write_text(json.dumps(combined, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved combined trend dataset to {args.output}")
    else:
        preview = {k: v["summary"][:3] for k, v in combined.items()}
        print(json.dumps(preview, ensure_ascii=False, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
