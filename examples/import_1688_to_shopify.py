"""Convert an upstream 1688/AliExpress Apify dataset into a ready-to-upload Shopify 28-column CSV."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("edgy_dock/china-shopify-importer").call(
    run_input={
        # Pass any upstream 1688/Taobao/AliExpress dataset ID, or direct productUrls / rawProducts
        "sourceDatasetId": os.getenv("SOURCE_DATASET_ID", ""),
        "targetLanguage": "en",
        "targetCurrency": "USD",
        "cnyExchangeRate": 0.14,
        "markupMultiplier": 2.5,
        "shippingBuffer": 3.0,
        "maxItems": 20,
    }
)

kvs = client.key_value_store(run["defaultKeyValueStoreId"])
csv_bytes = kvs.get_record("shopify_products.csv")["value"]
with open("shopify_products.csv", "wb") as f:
    f.write(csv_bytes if isinstance(csv_bytes, bytes) else str(csv_bytes).encode("utf-8"))
print("Saved shopify_products.csv from run:", run["id"])
