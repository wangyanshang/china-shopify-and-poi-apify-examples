"""Fetch structured China restaurant profile, dishes & group-buy deals without cookies."""
import json
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("edgy_dock/meituan-dianping-scraper").call(
    run_input={
        "mode": "shops",
        "shopUrls": ["https://www.dianping.com/shop/H6jEARbpZrXRecCg"],
        "venueJson": True,
        "maxItems": 5,
    }
)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(json.dumps(items, ensure_ascii=False, indent=2))
