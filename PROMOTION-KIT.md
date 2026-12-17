# Ready-to-Post Developer Promotion Kit (`edgy_dock` — 7 Public Apify Actors)

Use these factual, zero-hype copy templates across overseas developer and e-commerce communities. Every slug, input field, and output JSON key below is verified against the live public `edgy_dock` Actors on Apify Store.

> **Visual asset note**: Whenever sharing [`assets/china-to-shopify-pipeline.png`](assets/china-to-shopify-pipeline.png), keep its schematic disclaimer (`based on verified Apify Cloud run IKEc8iaA9ctbdG18j`) intact so readers know it is a pipeline diagram rather than a Shopify Admin UI screenshot. For social/community posts that require a visual attachment, pair copy with either this diagram or a real rendered output chart/table from your own run.

---

## 1. Apify Discord `#showcase` (Full 7-Actor Matrix Blurb)

**Attach**: `assets/china-to-shopify-pipeline.png`

**Copy**:
```text
Sharing our 7-Actor Apify toolkit + open Python/n8n examples repo under `edgy_dock`:

1) China E-Commerce & Local POI (256 MB, cookie-free)
• `edgy_dock/china-shopify-importer` — Chain any 1688 / Taobao / AliExpress `sourceDatasetId` or `rawProducts` JSON into 28-column `shopify_products.csv` + `woocommerce_products.csv` with EN/ES/DE/FR translation, variant flattening, FX markup pricing, and supplier PII scrubbing.
  https://apify.com/edgy_dock/china-shopify-importer
• `edgy_dock/meituan-dianping-scraper` — China restaurant profiles, ratings, signature dishes, group-buy deals, and 1,212+ city/district geo catalogs.
  https://apify.com/edgy_dock/meituan-dianping-scraper

2) China Social Trend Scrapers (gateway-backed cookie-free default + optional user session cookie)
• `edgy_dock/xiaohongshu-rednote-scraper` — RedNote notes (`noteId`, `likedCount`, `collectedCount`), creators & comments.
  https://apify.com/edgy_dock/xiaohongshu-rednote-scraper
• `edgy_dock/douyin-tiktok-cn-scraper` — Douyin videos (`awemeId`, `diggCount`, `playCount`), creators & comments.
  https://apify.com/edgy_dock/douyin-tiktok-cn-scraper
• `edgy_dock/weibo-scraper` — Weibo posts (`postId`, `repostsCount`, `attitudesCount`), users & hot-topic search.
  https://apify.com/edgy_dock/weibo-scraper

3) Lightweight 256 MB Public-API Monitors (zero auth/proxy required)
• `edgy_dock/federal-register-rule-monitor` — U.S. Federal Register `RULE`/`PRORULE`/`NOTICE` feed with `documentNumber`, `effectiveOn`, `commentsCloseOn`, and `agencies`.
  https://apify.com/edgy_dock/federal-register-rule-monitor
• `edgy_dock/pypi-release-intelligence` — Compare up to 20 PyPI packages for `daysSincePreviousRelease`, `prerelease`, `yanked`, `fileCount`, and `wheelCount`.
  https://apify.com/edgy_dock/pypi-release-intelligence

All Python runnable scripts (`--dry-run` supported) + n8n 1688-to-Shopify draft workflow JSON are in the companion GitHub repo.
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

## 3. Reddit `r/shopify` & `r/ecommerce` (Helpful Q&A Reply Template)

Use only when answering threads about importing 1688/Taobao/AliExpress wholesale catalogs into Shopify or WooCommerce CSVs:

```text
If you already have raw JSON or an Apify dataset from a 1688 / Taobao / AliExpress scraper, the painful part is usually not fetching the Chinese text—it's flattening Color × Size variants into Shopify's exact 28-column CSV schema, scrubbing Chinese supplier phone/WeChat strings, and translating option names consistently.

One lightweight workflow (256 MB on Apify, no custom Python glue needed):
1. Pass your upstream `sourceDatasetId` or `rawProducts` JSON to `edgy_dock/china-shopify-importer` (https://apify.com/edgy_dock/china-shopify-importer).
2. Configure `targetLanguage`, `cnyExchangeRate`, `markupMultiplier`, and `shippingBuffer`—it computes `Variant Price` and `Variant Compare At Price` and writes `shopify_products.csv` and `woocommerce_products.csv` directly into Key-Value Store.
3. If you automate with n8n, there is also a 3-node workflow JSON in the examples repo that posts normalized items straight to Shopify Admin REST API as `draft` products so you can review margins before publishing.
```

---

## 4. Reddit `r/webscraping` (China Data Extraction Technical Reply / Showcase)

Use in threads discussing scraping China platforms (Meituan/Dianping, Xiaohongshu/RedNote, Douyin, Weibo) without fighting brittle cookie setups:

```text
China platforms (Dianping, Xiaohongshu/RedNote, Douyin, Weibo) are tricky mostly because of login walls, dynamic tokens (`xsec_token`), and aggressive non-CN IP rate limits.

We split our Apify Actors (`edgy_dock`) by access pattern so runs fail cleanly instead of burning compute:
- `edgy_dock/meituan-dianping-scraper` (https://apify.com/edgy_dock/meituan-dianping-scraper): 256 MB, cookie-free restaurant POI profiles, ratings, dishes, group-buy deals, and 1,212+ China geo areas.
- `edgy_dock/xiaohongshu-rednote-scraper` (https://apify.com/edgy_dock/xiaohongshu-rednote-scraper): Outputs `{ noteId, title, authorNickname, likedCount, collectedCount, commentCount, noteUrl }`. Uses gateway-backed cookie-free search by default, or accepts an optional `cookie` for deep note details and comments.
- `edgy_dock/douyin-tiktok-cn-scraper` (https://apify.com/edgy_dock/douyin-tiktok-cn-scraper): Outputs `{ awemeId, title, authorNickname, diggCount, playCount, commentCount, awemeUrl }`.
- `edgy_dock/weibo-scraper` (https://apify.com/edgy_dock/weibo-scraper): Outputs `{ postId, text, authorName, repostsCount, commentsCount, attitudesCount, postUrl }` with `general`/`latest`/`hot`/`most_reposted` sorting.

All four use pay-per-event billing tied to `maxItems` so you only pay for delivered rows.
```

---

## 5. Reddit `r/Python` (PyPI Release Intelligence Snippet)

Use in threads about monitoring Python dependency release velocity, yanked versions, or wheel availability across multiple packages:

```text
If you want a quick scheduled snapshot of Python dependency health without writing another PyPI JSON parser, I packaged a tiny 256 MB Apify Actor called **PyPI Release Intelligence** (`edgy_dock/pypi-release-intelligence`, https://apify.com/edgy_dock/pypi-release-intelligence).

Pass 1–20 package names (`packages: ["fastapi", "httpx", "pydantic"]`, `maxPerPackage`, `includePrereleases`), and it normalizes public PyPI JSON metadata into flat JSON/CSV rows:

{
  "package": "fastapi",
  "version": "0.115.6",
  "firstUploadUtc": "2024-12-03T16:40:00+00:00",
  "daysSincePreviousRelease": 14.2,
  "prerelease": false,
  "yanked": false,
  "fileCount": 2,
  "wheelCount": 1,
  "sourceUrl": "https://pypi.org/project/fastapi/0.115.6/"
}

Handy for catching yanked releases, packages that stopped publishing wheels, or comparing release cadence across competing libraries.
```

---

## 6. Hacker News (`Show HN`) & Dev.to Snippets

### Option A: Show HN — Lightweight Regulatory + Dependency Monitors (`256 MB`)

**Title**: `Show HN: Two 256MB Scheduled Monitors for U.S. Federal Register Rules and PyPI Releases`

**Text**:
```text
I built two small, single-purpose Apify Actors (256 MB RAM, zero auth/proxies, strictly public APIs) to turn messy upstream JSON into clean, deduplicated datasets you can schedule or pipe into webhooks/spreadsheets:

1. US Federal Register Rule Monitor (https://apify.com/edgy_dock/federal-register-rule-monitor)
Filter by `fromDate`/`toDate`, `keyword`, `agencySlugs` (e.g. `environmental-protection-agency`), and `documentTypes` (`RULE`, `PRORULE`, `NOTICE`, `PRESDOCU`). Each row contains `documentNumber`, `type`, `title`, `publicationDate`, `effectiveOn`, `commentsCloseOn`, `agencies`, `abstract`, and `sourceUrl`.

2. PyPI Release Intelligence (https://apify.com/edgy_dock/pypi-release-intelligence)
Pass up to 20 PyPI packages to export `version`, `firstUploadUtc`, `daysSincePreviousRelease`, `prerelease`, `yanked`, `fileCount`, and `wheelCount`—useful for spotting yanked releases or missing wheels in CI/dependency reviews.

Runnable Python example (`--dry-run` supported) is included in the examples repo under `examples/monitor_us_rules_and_pypi.py`. Feedback on schema fields or additional public-data monitors is welcome.
```

### Option B: Dev.to Technical Post Outline — Cross-Border 1688-to-Shopify + China Social Trend Pipeline

**Title**: `Automating China E-Commerce & Social Trend Pipelines with Python, n8n, and Apify`

**Intro & Schema Callout**:
```markdown
Building cross-border e-commerce or China market-research pipelines usually stalls in two places:
1. Raw 1688/Taobao product JSON still needs SKU variant flattening, FX markup math, PII scrubbing, and English SEO copy before Shopify accepts the CSV.
2. Tracking consumer demand across Xiaohongshu (RedNote), Douyin, Weibo, and Dianping requires normalizing very different engagement schemas (`likedCount`/`collectedCount` vs `diggCount`/`playCount` vs `attitudesCount`/`repostsCount`).

In the companion examples repo, you can run all four pipelines from Python (`apify-client`) or import a ready-made n8n workflow (`workflows/n8n-1688-to-shopify-drafts.json`) that pushes translated 1688 listings directly to Shopify Admin API as Drafts:
- `edgy_dock/china-shopify-importer` → `shopify_products.csv` + `woocommerce_products.csv`
- `edgy_dock/meituan-dianping-scraper` → structured restaurant POI + deals JSON
- `edgy_dock/xiaohongshu-rednote-scraper`, `edgy_dock/douyin-tiktok-cn-scraper`, `edgy_dock/weibo-scraper` → normalized China social trend snapshots
```
