# n8n Workflow: 1688 & Taobao Products → English Shopify Drafts

This n8n workflow connects [`edgy_dock/china-shopify-importer`](https://apify.com/edgy_dock/china-shopify-importer) directly to the Shopify Admin REST API (`2024-10`) so every Chinese wholesale SKU is AI-translated, currency-marked up, scrubbed of supplier PII, and created as a **Draft Product** in your Shopify store.

## 3-Step Import & Setup

1. **Import Workflow**: In n8n, open **Workflows → Import from File** and select [`n8n-1688-to-shopify-drafts.json`](n8n-1688-to-shopify-drafts.json).
2. **Set Environment Variables** (no hardcoded credentials in the workflow JSON):
   - `APIFY_TOKEN` — Your Apify API token
   - `SHOPIFY_STORE_DOMAIN` — e.g. `your-store.myshopify.com`
   - `SHOPIFY_ACCESS_TOKEN` — Shopify Admin API token with `write_products` scope
3. **Run & Customize**:
   - Replace `rawProducts` with `"sourceDatasetId": "{{ $json.defaultDatasetId }}"` if chaining after any 1688, Taobao, or AliExpress scraper node, or keep `"productUrls"` for gateway URL imports.
   - Click **Test workflow** — products appear under **Shopify Admin → Products (Draft)** ready for final review before publishing.
