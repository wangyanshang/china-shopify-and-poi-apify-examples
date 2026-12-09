# China Commercial Data & 1688-to-Shopify CSV Examples (No Cookie Required)

![1688 / Taobao / AliExpress to Shopify & WooCommerce Pipeline](assets/china-to-shopify-pipeline.png)

Practical code examples, **n8n automation workflow JSON**, and verified sample outputs for extracting China restaurant/POI data and converting **1688, Taobao, Tmall, and AliExpress** wholesale products into **28-column Shopify & WooCommerce CSV import files** via Apify Actors.

## Included Actors & Live Public Demos (`edgy_dock`)

1. **[1688, Taobao & AliExpress to Shopify CSV Importer](https://apify.com/edgy_dock/china-shopify-importer)** (`edgy_dock/china-shopify-importer`)
   - Convert upstream `1688` / `Taobao` / `Alibaba` / `AliExpress` Dataset IDs (`sourceDatasetId`), JSON items (`rawProducts`), or product URLs directly into **28-column Shopify Product CSV** (`shopify_products.csv`) and **WooCommerce CSV** (`woocommerce_products.csv`).
   - Built-in AI English/Spanish/German/French SEO translation, variant matrix flattening, FX + markup pricing, and supplier PII scrubbing (`256 MB` memory, zero cookies needed for dataset conversion).
   - Live Public Examples on Apify Store:
     - [1688 Wholesale to English Shopify CSV Demo](https://apify.com/edgy_dock/china-shopify-importer/examples/1688-wholesale-to-shopify-csv-demo)
     - [Taobao & 1688 Apparel Variants to English Shopify CSV](https://apify.com/edgy_dock/china-shopify-importer/examples/taobao-to-shopify-multi-variant-csv)
     - [1688 China Wholesale to WooCommerce Product Import CSV](https://apify.com/edgy_dock/china-shopify-importer/examples/china-wholesale-to-woocommerce-csv)
   - Sample outputs: [shopify_products_sample.csv](samples/shopify_products_sample.csv) · [woocommerce_products_sample.csv](samples/woocommerce_products_sample.csv)

2. **[Meituan & Dianping Scraper — China Restaurants, POI & Areas](https://apify.com/edgy_dock/meituan-dianping-scraper)** (`edgy_dock/meituan-dianping-scraper`)
   - Cookie-free China local business profiles, ratings, signature dishes, group-buy deals, and 1,212+ China city/district/business-area catalogs (`256 MB`, PII-filtered, zero-charge fallback when unavailable).
   - Live Public Examples on Apify Store:
     - [Beijing Restaurant POI, Recommended Dishes & Deals Sample](https://apify.com/edgy_dock/meituan-dianping-scraper/examples/beijing-roast-duck-venue-deals)
     - [Shanghai Hotpot Restaurants & Ratings — Dianping No-Cookie](https://apify.com/edgy_dock/meituan-dianping-scraper/examples/shanghai-hotpot-restaurants-dianping)
     - [China City Catalog (`geo`)](https://apify.com/edgy_dock/meituan-dianping-scraper/examples/china-city-catalog)
   - Sample output: [dianping_venue_sample.json](samples/dianping_venue_sample.json)

## n8n Workflow Automation (One-Click Import)

Import [`workflows/n8n-1688-to-shopify-drafts.json`](workflows/n8n-1688-to-shopify-drafts.json) into n8n to automatically translate Chinese wholesale items via `edgy_dock/china-shopify-importer` and push them straight to Shopify Admin REST API as **Draft Products**. Setup steps in [`workflows/README.md`](workflows/README.md).

## Quick Start (Python)

```bash
pip install apify-client
export APIFY_TOKEN="<YOUR_APIFY_TOKEN>"
python examples/import_1688_to_shopify.py
python examples/fetch_dianping_poi.py
```

Ready-to-post launch & community Q&A templates live in [`PROMOTION-KIT.md`](PROMOTION-KIT.md).
