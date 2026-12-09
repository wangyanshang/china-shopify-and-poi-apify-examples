# Ready-to-Post High-ROI Promotion Kit (`edgy_dock` Apify Actors)

Use these ready-to-copy templates (paired with [`assets/china-to-shopify-pipeline.png`](assets/china-to-shopify-pipeline.png)) for one-time high-signal distribution channels—zero daily social spam needed.

> **Important disclaimer**: Keep the schematic label (`based on verified Apify Cloud run IKEc8iaA9ctbdG18j`) intact whenever sharing [`assets/china-to-shopify-pipeline.png`](assets/china-to-shopify-pipeline.png) so readers know it is a pipeline diagram of real run output rather than a Shopify Admin screenshot.

---

## 1. Apify Discord `#showcase` (1-Time Launch Post + Attachment)

**Attach**: `assets/china-to-shopify-pipeline.png`

**Copy**:
```text
Built a 256MB companion utility for cross-border sellers & Apify automation pipelines:
China Wholesale (1688 / Taobao / AliExpress) → Shopify & WooCommerce CSV Importer (`edgy_dock/china-shopify-importer`)

Most 1688/Taobao scrapers output nested Chinese JSON with supplier contact strings and CNY tier pricing that break Shopify imports. You can chain this directly downstream using `sourceDatasetId` from any upstream 1688/Taobao/AliExpress dataset:
• Strips supplier phone/WeChat PII (`CN-Supply-*` vendor code)
• Translates titles, HTML bullets & SKU option names (`en` / `es` / `de` / `fr`)
• Flattens Color × Size variants into 28-column `shopify_products.csv` + `woocommerce_products.csv`
• Applies `round(costCny * fxRate * markupMultiplier + shippingBuffer, 2)`
• Runs on 256MB with zero-charge safety on unavailable uncached URLs

Actor: https://apify.com/edgy_dock/china-shopify-importer
Examples + n8n Draft-Product Workflow JSON included in the companion repo!
```

---

## 2. n8n Creator Template Submission (`n8n.io/workflows`)

- **Template Title**: `Import 1688 & Taobao Wholesale Products to Shopify Drafts with AI Translation`
- **Category**: `E-Commerce`, `AI`, `Sales`
- **Workflow JSON**: [`workflows/n8n-1688-to-shopify-drafts.json`](workflows/n8n-1688-to-shopify-drafts.json)
- **Creator Summary**:
  ```text
  Automatically convert Chinese wholesale product listings (1688 / Taobao / AliExpress Dataset IDs, JSON items, or URLs) into English-translated Shopify Draft products with multi-variant pricing and supplier PII removed.

  How it works:
  1. Trigger manually (or connect to a Schedule / Google Sheet / Webhook trigger).
  2. Call Apify Actor `edgy_dock/china-shopify-importer` to translate copy, normalize SKUs, scrub Chinese vendor phone/WeChat strings, and apply retail FX markup pricing.
  3. POST the normalized product object into Shopify Admin REST API (`2024-10`) with `status: "draft"` so merchants can review margins before publishing live.
  ```

---

## 3. Shopify Community / Reddit (`r/shopify`, `r/dropshipping`, `r/n8n`) Q&A Answer Template

Use only as helpful replies when someone asks how to translate/import 1688 or Taobao products into Shopify CSV / drafts (do not spam promotional top-level threads):

```text
If you already export product JSON or a dataset from a 1688 / Taobao / AliExpress scraper, the trickiest part isn't downloading the raw Chinese text—it's flattening variant child rows into Shopify's 28-column CSV schema, translating option names/values cleanly, and stripping Chinese vendor phone numbers/promo noise before upload.

A fast pipeline without writing custom Python every time:
1. Run `edgy_dock/china-shopify-importer` on Apify (256MB) and pass either your upstream `sourceDatasetId` or `rawProducts` JSON.
2. Set `cnyExchangeRate`, `markupMultiplier`, and `shippingBuffer`—it computes `Variant Price` + `Variant Compare At Price` automatically and saves ready-to-import `shopify_products.csv` and `woocommerce_products.csv` files directly in Key-Value Store.
3. If you use n8n, there is also a 3-node workflow JSON in the examples repo that sends translated multi-variant items straight to Shopify Admin API as `draft` products.
```
