#!/usr/bin/env bash
set -euo pipefail

INSTALLEE="$HOME/.trade-prediction-version"

cd "$(dirname "$0")"

git fetch --quiet origin production
nouvelle=$(git rev-parse FETCH_HEAD)
actuelle=$(cat "$INSTALLEE" 2>/dev/null || true)

if [ "$nouvelle" = "$actuelle" ]; then
  exit 0
fi

echo "$(date '+%F %T') installation de ${nouvelle:0:7}"
git merge --ff-only --quiet FETCH_HEAD
docker compose up -d --build
echo "$nouvelle" > "$INSTALLEE"
echo "$(date '+%F %T') terminé"