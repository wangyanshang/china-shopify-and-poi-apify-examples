# Apify Actors Showcase — China E-Commerce, Social Trends, Local POI & U.S. Compliance / PyPI Monitors (`edgy_dock`)

![1688 / Taobao / AliExpress to Shopify & WooCommerce Pipeline](assets/china-to-shopify-pipeline.png)

Practical Python examples, an **n8n automation workflow JSON**, and verified sample outputs for all **7 public Apify Actors** published under [`edgy_dock`](https://apify.com/edgy_dock):

- **China Cross-Border & Local Commerce**: 1688/Taobao/AliExpress → 28-column Shopify & WooCommerce CSV importer, plus Meituan & Dianping POI / restaurant datasets.
- **China Social & Consumer Trend Intelligence**: Xiaohongshu (RedNote), Douyin (TikTok China), and Weibo search, creator, and engagement scrapers with gateway-backed cookie-free routing or optional user session cookies.
- **U.S. Regulatory & Python Ecosystem Monitors**: Lightweight `256 MB` public-API monitors for U.S. Federal Register rulemaking and PyPI package release cadence.

## Full 7-Actor Catalog (`edgy_dock`)

| # | Actor | Category | Key Output | Store Link |
|---|---|---|---|---|
| 1 | `edgy_dock/china-shopify-importer` | Cross-Border E-Commerce | 28-column `shopify_products.csv` & `woocommerce_products.csv` | [Open on Apify Store](https://apify.com/edgy_dock/china-shopify-importer) |
| 2 | `edgy_dock/meituan-dianping-scraper` | China Local POI & F&B | Restaurant profiles, ratings, signature dishes, group-buy deals, 1,212+ geo areas | [Open on Apify Store](https://apify.com/edgy_dock/meituan-dianping-scraper) |
| 3 | `edgy_dock/xiaohongshu-rednote-scraper` | China Social (RedNote) | Notes (`noteId`, `title`, `likedCount`, `collectedCount`, `commentCount`), creators & comments | [Open on Apify Store](https://apify.com/edgy_dock/xiaohongshu-rednote-scraper) |
| 4 | `edgy_dock/douyin-tiktok-cn-scraper` | China Short Video (Douyin) | Videos (`awemeId`, `title`, `diggCount`, `playCount`, `commentCount`), creators & comments | [Open on Apify Store](https://apify.com/edgy_dock/douyin-tiktok-cn-scraper) |
| 5 | `edgy_dock/weibo-scraper` | China Social & Sentiment | Posts (`postId`, `text`, `repostsCount`, `commentsCount`, `attitudesCount`), users & hot-topic search | [Open on Apify Store](https://apify.com/edgy_dock/weibo-scraper) |
| 6 | `edgy_dock/federal-register-rule-monitor` | U.S. Regulatory Compliance | Final/proposed rules & notices (`documentNumber`, `effectiveOn`, `commentsCloseOn`, `agencies`, `abstract`) | [Open on Apify Store](https://apify.com/edgy_dock/federal-register-rule-monitor) |
| 7 | `edgy_dock/pypi-release-intelligence` | Python Dependency Intelligence | Release cadence (`daysSincePreviousRelease`, `prerelease`, `yanked`, `fileCount`, `wheelCount`) | [Open on Apify Store](https://apify.com/edgy_dock/pypi-release-intelligence) |

---

## Actor Details, Live Demos & Sample Outputs

### 1. [1688, Taobao & AliExpress to Shopify CSV Importer](https://apify.com/edgy_dock/china-shopify-importer) (`edgy_dock/china-shopify-importer`)
- Convert upstream `1688` / `Taobao` / `Alibaba` / `AliExpress` Dataset IDs (`sourceDatasetId`), JSON items (`rawProducts`), or product URLs directly into **28-column Shopify Product CSV** (`shopify_products.csv`) and **WooCommerce CSV** (`woocommerce_products.csv`).
- Built-in AI English/Spanish/German/French SEO translation, variant matrix flattening, FX + markup pricing, and supplier PII scrubbing (`256 MB` memory, zero cookies needed for dataset conversion).
- Live Public Examples on Apify Store:
  - [1688 Wholesale to English Shopify CSV Demo](https://apify.com/edgy_dock/china-shopify-importer/examples/1688-wholesale-to-shopify-csv-demo)
  - [Taobao & 1688 Apparel Variants to English Shopify CSV](https://apify.com/edgy_dock/china-shopify-importer/examples/taobao-to-shopify-multi-variant-csv)
  - [1688 China Wholesale to WooCommerce Product Import CSV](https://apify.com/edgy_dock/china-shopify-importer/examples/china-wholesale-to-woocommerce-csv)
- Sample outputs: [`samples/shopify_products_sample.csv`](samples/shopify_products_sample.csv) · [`samples/woocommerce_products_sample.csv`](samples/woocommerce_products_sample.csv)
- Python example: [`examples/import_1688_to_shopify.py`](examples/import_1688_to_shopify.py)

### 2. [Meituan & Dianping Scraper — China Restaurants, POI & Areas](https://apify.com/edgy_dock/meituan-dianping-scraper) (`edgy_dock/meituan-dianping-scraper`)
- Cookie-free China local business profiles, ratings, signature dishes, group-buy deals, and 1,212+ China city/district/business-area catalogs (`256 MB`, PII-filtered, zero-charge fallback when unavailable).
- Live Public Examples on Apify Store:
  - [Beijing Restaurant POI, Recommended Dishes & Deals Sample](https://apify.com/edgy_dock/meituan-dianping-scraper/examples/beijing-roast-duck-venue-deals)
  - [Shanghai Hotpot Restaurants & Ratings — Dianping No-Cookie](https://apify.com/edgy_dock/meituan-dianping-scraper/examples/shanghai-hotpot-restaurants-dianping)
  - [China City Catalog (`geo`)](https://apify.com/edgy_dock/meituan-dianping-scraper/examples/china-city-catalog)
- Sample output: [`samples/dianping_venue_sample.json`](samples/dianping_venue_sample.json)
- Python example: [`examples/fetch_dianping_poi.py`](examples/fetch_dianping_poi.py)

### 3. [Xiaohongshu (RedNote) Scraper — Notes, Creators, Comments](https://apify.com/edgy_dock/xiaohongshu-rednote-scraper) (`edgy_dock/xiaohongshu-rednote-scraper`)
- Extract Xiaohongshu / RedNote search results (`searchKeywords`), note URLs (`noteUrls`), and creator profiles (`creatorUrls`) with structured likes, saves (`collectedCount`), and comment counts.
- Supports **cookie-free gateway-backed collection** out of the box when `cookie` is omitted, or pass your own authorized session cookie for deep note details (`fetchNoteDetails`) and comments (`maxCommentsPerNote`).
- Pay-per-event billing stops cleanly when your `maxItems` cap is reached.
- Python example: [`examples/fetch_china_social_trends.py`](examples/fetch_china_social_trends.py)

### 4. [Douyin (TikTok China) Scraper — Videos, Creators, Comments](https://apify.com/edgy_dock/douyin-tiktok-cn-scraper) (`edgy_dock/douyin-tiktok-cn-scraper`)
- Research public Douyin keyword searches (`searchKeywords`), individual video URLs (`videoUrls`), and creator profiles (`creatorUrls`) with structured `awemeId`, `diggCount`, `playCount`, `commentCount`, and `awemeUrl`.
- Supports **gateway-backed cookie-free runs** when `cookie` is omitted, or pass an authorized session cookie + proxy config for full video details and comment extraction.
- Python example: [`examples/fetch_china_social_trends.py`](examples/fetch_china_social_trends.py)

### 5. [Weibo 微博 Scraper — Posts, Users, Comments & Hot Search](https://apify.com/edgy_dock/weibo-scraper) (`edgy_dock/weibo-scraper`)
- Collect Weibo posts (`searchKeywords`, `postUrls`) and user timelines (`userUrls`) sorted by `general`, `latest`, `hot`, or `most_reposted`, outputting `postId`, `text`, `authorName`, `repostsCount`, `commentsCount`, `attitudesCount`, and `postUrl`.
- Supports **gateway-backed cookie-free fallback** or user-supplied session cookies for deep long-text posts and comments.
- Python example: [`examples/fetch_china_social_trends.py`](examples/fetch_china_social_trends.py)

### 6. [US Federal Register Rule Monitor](https://apify.com/edgy_dock/federal-register-rule-monitor) (`edgy_dock/federal-register-rule-monitor`)
- Track U.S. Federal Register `RULE`, `PRORULE`, `NOTICE`, and `PRESDOCU` filings by date window (`fromDate`/`toDate`), full-text `keyword`, and `agencySlugs` (e.g. `environmental-protection-agency`, `securities-and-exchange-commission`).
- Runs on `256 MB` directly against the public Federal Register API (no cookies or proxies needed) and exports deduplicated `documentNumber`, `type`, `title`, `publicationDate`, `effectiveOn`, `commentsCloseOn`, `agencies`, `abstract`, and `sourceUrl`.
- Python example: [`examples/monitor_us_rules_and_pypi.py`](examples/monitor_us_rules_and_pypi.py)

### 7. [PyPI Release Intelligence](https://apify.com/edgy_dock/pypi-release-intelligence) (`edgy_dock/pypi-release-intelligence`)
- Compare release cadence across 1–20 Python packages (`packages`, `maxPerPackage`, `includePrereleases`) from public PyPI JSON metadata on `256 MB`.
- Outputs `package`, `version`, `firstUploadUtc`, `daysSincePreviousRelease`, `prerelease`, `yanked`, `fileCount`, `wheelCount`, and `sourceUrl`—ready for dependency hygiene audits, wheel-coverage checks, and competitor release tracking.
- Python example: [`examples/monitor_us_rules_and_pypi.py`](examples/monitor_us_rules_and_pypi.py)

---

## n8n Workflow Automation (One-Click Import)

Import [`workflows/n8n-1688-to-shopify-drafts.json`](workflows/n8n-1688-to-shopify-drafts.json) into n8n to automatically translate Chinese wholesale items via `edgy_dock/china-shopify-importer` and push them straight to Shopify Admin REST API as **Draft Products**. Setup steps in [`workflows/README.md`](workflows/README.md).

## Quick Start (Python)

```bash
pip install apify-client
export APIFY_TOKEN="<YOUR_APIFY_TOKEN>"

# 1. Convert an upstream 1688/Taobao/AliExpress dataset into Shopify CSV
python examples/import_1688_to_shopify.py

# 2. Fetch Meituan / Dianping restaurant POI & deals (no cookie required)
python examples/fetch_dianping_poi.py

# 3. Extract Xiaohongshu (RedNote), Douyin & Weibo trends (add --dry-run to preview inputs)
python examples/fetch_china_social_trends.py --dry-run
python examples/fetch_china_social_trends.py --platforms xhs douyin weibo --max-items 10

# 4. Monitor U.S. Federal Register rules + PyPI release cadence (add --dry-run to preview inputs)
python examples/monitor_us_rules_and_pypi.py --dry-run
python examples/monitor_us_rules_and_pypi.py --days-back 14 --packages fastapi,httpx,pydantic
```

Ready-to-post launch & overseas developer community templates live in [`PROMOTION-KIT.md`](PROMOTION-KIT.md).
