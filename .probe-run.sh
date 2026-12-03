#!/usr/bin/env bash
while read -r host url; do
  [ -z "$host" ] && continue
  res=$(curl -sS -o /dev/null -w "%{http_code} %{time_total}" --max-time 8 "$url" 2>&1) || res="CURL_FAIL $res"
  printf "%s\t%s\n" "$host" "$res"
done < .probe-hosts.txt
