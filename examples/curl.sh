#!/usr/bin/env bash
# Lobsters API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Lobsters API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh trending
#   bash examples/curl.sh tag_posts rust
#   bash examples/curl.sh post_detail "<story url>" # https://lobste.rs/s/<short_id> / a story url
#   bash examples/curl.sh comments "<story url>"
#   bash examples/curl.sh profile jcs
#
# 翻页：把响应里的 next_page_token 放进 params.page_token 再调一次，每页算一次调用。
# Next page: send the response's next_page_token back as params.page_token. Each page is one call.
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <trending|tag_posts|post_detail|comments|profile> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a tag, a story url or a username" >&2; exit 2; }; }

case "$action" in
  trending)               params="{}" ;;
  tag_posts)              need; params="{\"tag\":\"$value\"}" ;;
  post_detail | comments) need; params="{\"url\":\"$value\"}" ;;
  profile)                need; params="{\"username\":\"$value\"}" ;;
  *) echo "unknown action: $action (use trending, tag_posts, post_detail, comments or profile)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"lobsters\",\"action\":\"$action\",\"params\":$params}"
echo
