#!/usr/bin/env bash
# Temporary probe helper for api-health-probe run. Reads "host url" pairs on stdin.
FMT='%{http_code} %{time_total}'
while read -r host url; do
  [ -z "$host" ] && continue
  out=$(curl -sS -o /dev/null -w "$FMT" --max-time 8 "$url" 2>/dev/null)
  rc=$?
  if [ $rc -ne 0 ] || [ -z "$out" ]; then
    echo "$host|CURLFAIL:$rc"
  else
    echo "$host|$out"
  fi
done
