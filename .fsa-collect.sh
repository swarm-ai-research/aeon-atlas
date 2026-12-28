#!/bin/bash
# Collect enabled skill slugs from each POWER+ACTIVE fork
set -e

PARENT="aeonfun/diel-cloud"

# Build upstream slug universe
UNIVERSE=$(gh api "repos/${PARENT}/contents/catalog/skills.json" --jq '.content' | base64 -d | jq -r '.skills[] | .slug' | sort)

declare -A ENABLED_COUNTS
while IFS= read -r slug; do
  ENABLED_COUNTS["$slug"]=0
done <<< "$UNIVERSE"

FORKS=(
  "swarm-ai-research/aeon-atlas"
  "NurstarK/aeon-upstream"
  "damo-nu11/aeon-minebean"
  "ukiyo-p/aeon"
  "icepy/aeon-token"
  "madebyshun/blueagent-aeon"
  "Bastiansure/aeon-bastiansure"
  "resoulboy-dotcom/aeon"
  "Boodszw/Boodszw_Bread"
  "youpsla/aeon"
  "njfyanf9-a11y/aeon-njfyanf9-a11y"
  "beijiangqukuailian/aeon"
  "ether-btc/aeon"
  "o8613844-cpu/aeon-o8613844-cpu"
  "basedbuddy/base-watch"
  "aeonone/aeon-aeonone"
  "Polo1967/aeon-polo1967"
  "zonahbear/aeon-zonahbear"
  "Rizkijack/aeon-rizkijack"
  "FggDarkOnee420/Fgg-aeon"
  "CamillaTeston/aeon"
  "ufodollar/aeon-ufodollar"
  "mohammadi0011/aeon"
  "TSRYWM/aeon-tsrym"
  "6666Hz01/aeon-6666hz01"
  "muhammadbasit-lab/aeon-muhammadbasit-lab"
  "nhutminh159/aeon-nhutminh159"
  "rauhaton/aeon-rauhaton"
  "leventcakmak/levobot"
  "alexverify/aeon"
  "mervwtf/aeon-mervwtf"
  "stevenclaus00/aeon-AIGUY"
  "Skalda555/aeon"
  "enuno/noesis-aeon"
  "omerf3450-lab/aeon"
  "Svector-anu/aeon"
)

READABLE=0
UNREADABLE=0
TOTAL=${#FORKS[@]}

for FORK in "${FORKS[@]}"; do
  DEFAULT_BRANCH="main"

  CONTENT=$(gh api "repos/${FORK}/contents/aeon.yml?ref=${DEFAULT_BRANCH}" --jq '.content' 2>/dev/null)

  if [ -z "$CONTENT" ] || [ "$CONTENT" = "null" ]; then
    echo "UNREADABLE: $FORK (empty/404)" >&2
    UNREADABLE=$((UNREADABLE + 1))
    continue
  fi

  YML=$(echo "$CONTENT" | base64 -d 2>/dev/null)
  if [ -z "$YML" ]; then
    echo "UNREADABLE: $FORK (decode failed)" >&2
    UNREADABLE=$((UNREADABLE + 1))
    continue
  fi

  ENABLED=$(echo "$YML" | grep -oE '^[[:space:]]*[A-Za-z0-9_-]+:[[:space:]]*\{[^}]*enabled:[[:space:]]*true' | sed -E 's/^[[:space:]]*([A-Za-z0-9_-]+):.*/\1/' | sort -u)

  UPSTREAM_ENABLED=0
  if [ -n "$ENABLED" ]; then
    while IFS= read -r slug; do
      if echo "$UNIVERSE" | grep -qx "$slug"; then
        ENABLED_COUNTS["$slug"]=$((${ENABLED_COUNTS["$slug"]:-0} + 1))
        UPSTREAM_ENABLED=$((UPSTREAM_ENABLED + 1))
      fi
    done <<< "$ENABLED"
  fi

  echo "READABLE: $FORK ($UPSTREAM_ENABLED upstream slugs enabled)" >&2
  READABLE=$((READABLE + 1))
done

echo "===SUMMARY==="
echo "READABLE:$READABLE"
echo "UNREADABLE:$UNREADABLE"
echo "TOTAL:$TOTAL"
echo "===COUNTS==="
while IFS= read -r slug; do
  count=${ENABLED_COUNTS["$slug"]:-0}
  echo "$count $slug"
done <<< "$UNIVERSE"
