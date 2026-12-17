#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
REPO_NAME="${1:-china-shopify-and-poi-apify-examples}"

command -v gh >/dev/null || { echo "Please install GitHub CLI: brew install gh"; exit 1; }
if ! gh auth status >/dev/null 2>&1; then
  echo "First authenticate GitHub CLI:"
  gh auth login
fi

cd "${ROOT}"
gh repo create "${REPO_NAME}" --public --source=. --remote=origin --push \
  --description "Python examples, n8n workflow, and sample datasets for all 7 edgy_dock Apify Actors: 1688-to-Shopify CSV, Meituan/Dianping, Xiaohongshu/RedNote, Douyin, Weibo, US Federal Register, and PyPI Release Intelligence"

gh repo edit "${REPO_NAME}" \
  --add-topic "1688-scraper" \
  --add-topic "taobao-scraper" \
  --add-topic "shopify-csv" \
  --add-topic "woocommerce" \
  --add-topic "meituan" \
  --add-topic "dianping" \
  --add-topic "xiaohongshu" \
  --add-topic "rednote" \
  --add-topic "douyin" \
  --add-topic "weibo" \
  --add-topic "federal-register" \
  --add-topic "pypi" \
  --add-topic "n8n-workflow" \
  --add-topic "apify-actor"

echo "✅ Published public SEO sample repo with topics: ${REPO_NAME}"
