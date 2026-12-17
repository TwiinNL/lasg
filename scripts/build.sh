#!/usr/bin/env bash
# Lokale build: graaf + Hugo + Pagefind (zelfde stappen als CI).
#   ./scripts/build.sh          productie-baseURL uit hugo.toml
#   ./scripts/build.sh local    baseURL=http://localhost:8088/
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I scripts/lasg_graph.py
python3 -I scripts/gen_cms_config.py
BASEURL_ARG=()
[[ "${1:-}" == "local" ]] && BASEURL_ARG=(--baseURL "http://localhost:8088/")
rm -rf public
hugo --minify --gc "${BASEURL_ARG[@]}"
if command -v pagefind >/dev/null 2>&1; then pagefind --site public; else npx -y pagefind --site public; fi
echo; echo "Klaar. Serveer lokaal met:  python3 -m http.server 8088 --directory public"
