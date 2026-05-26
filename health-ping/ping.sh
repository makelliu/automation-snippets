#!/usr/bin/env bash
# Exit 0 if URL returns 2xx/3xx, 1 otherwise — for cron monitoring
URL="${1:?Usage: ping.sh URL}"
code=$(curl -o /dev/null -s -w '%{http_code}' --max-time 15 "$URL")
if [[ "$code" =~ ^[23] ]]; then
  echo "OK $code $URL"
  exit 0
fi
echo "FAIL $code $URL" >&2
exit 1
