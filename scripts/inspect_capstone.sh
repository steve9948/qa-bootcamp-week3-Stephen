#!/usr/bin/env bash
set -euo pipefail

echo "=== 1. Existing Fixtures in tests/ ==="
grep -rn "def .*fixture\|@pytest\.fixture" tests/ --exclude-dir=__pycache__ || true

echo -e "\n=== 2. Routes & Endpoints in Project ==="
grep -rnE "@(app|router)\.(get|post|put|patch|delete)\(|path\(|re_path\(|/carts|/items|/products|/orders" . \
  --exclude-dir={venv,.git,.pytest_cache,__pycache__,node_modules} || true

echo -e "\n=== 3. Response / JSON Keys in Tests ==="
grep -rnE "\.json\(\)|response\[" tests/ --exclude-dir=__pycache__ || true

echo -e "\n=== 4. SQLite Tables & Columns (data/shop.db) ==="
if [ -f "data/shop.db" ]; then
  sqlite3 -readonly "data/shop.db" ".tables"
  for tbl in $(sqlite3 -readonly "data/shop.db" "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';"); do
    echo "--- PRAGMA table_info($tbl) ---"
    sqlite3 -readonly "data/shop.db" "PRAGMA table_info($tbl);"
  done
else
  echo "data/shop.db not found in $(pwd)"
fi