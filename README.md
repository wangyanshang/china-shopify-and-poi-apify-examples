# China Commercial Data & 1688-to-Shopify CSV Examples (No Cookie Required)

Practical code examples and verified sample outputs for extracting China restaurant/POI data and converting 1688/Taobao/AliExpress wholesale products into **Shopify & WooCommerce CSV import files** via Apify Actors.

## Included Actors (`edgy_dock`)

1. **[1688, Taobao & AliExpress to Shopify CSV Importer](https://apify.com/edgy_dock/china-shopify-importer)** (`edgy_dock/china-shopify-importer`)
   - Convert upstream `1688` / `Taobao` / `Alibaba` / `AliExpress` Dataset IDs, product URLs, or JSON directly into **28-column Shopify Product CSV** (`shopify_products.csv`) and **WooCommerce CSV** (`woocommerce_products.csv`).
   - Built-in AI English/Spanish/German/French SEO translation, variant matrix flattening, FX + markup pricing, and supplier PII scrubbing.
   - Sample outputs: [shopify_products_sample.csv](samples/shopify_products_sample.csv) · [woocommerce_products_sample.csv](samples/woocommerce_products_sample.csv)

2. **[Meituan & Dianping Scraper — China Restaurants, POI & Areas](https://apify.com/edgy_dock/meituan-dianping-scraper)** (`edgy_dock/meituan-dianping-scraper`)
   - Cookie-free China local business profiles, ratings, signature dishes, group-buy deals, and 1,212+ China city/district/business-area catalogs.
   - Sample output: [dianping_venue_sample.json](samples/dianping_venue_sample.json)

## Quick Start

```bash
pip install apify-client
export APIFY_TOKEN="<YOUR_APIFY_TOKEN>"
python examples/import_1688_to_shopify.py
python examples/fetch_dianping_poi.py
```
