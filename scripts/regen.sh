#!/usr/bin/env bash
# Regenerate the Repull Go client from the live OpenAPI spec.
#
# Requires:
#   go install github.com/oapi-codegen/oapi-codegen/v2/cmd/oapi-codegen@latest
#
# Usage:
#   ./scripts/regen.sh
#
# The snapshot at openapi/v1.json is overwritten with whatever
# https://api.repull.dev/openapi.json returns. Commit both the snapshot and the
# regenerated *.gen.go files in the same change so the SDK and its source of
# truth stay in lockstep.
set -euo pipefail

cd "$(dirname "$0")/.."

SPEC_URL="${REPULL_OPENAPI_URL:-https://api.repull.dev/openapi.json}"
SNAPSHOT="openapi/v1.json"

echo "==> fetching $SPEC_URL"
curl -fsSL "$SPEC_URL" -o "$SNAPSHOT"
echo "    snapshot updated: $SNAPSHOT ($(wc -c <"$SNAPSHOT") bytes)"

if ! command -v oapi-codegen >/dev/null 2>&1; then
  echo "oapi-codegen not on PATH. install with:"
  echo "  go install github.com/oapi-codegen/oapi-codegen/v2/cmd/oapi-codegen@latest"
  exit 1
fi

# oapi-codegen generates from a prepared copy of the spec (see
# scripts/prepare-spec.py); the snapshot itself stays byte-identical to live.
GEN_SPEC="$(mktemp --suffix=.json)"
trap 'rm -f "$GEN_SPEC"' EXIT
echo "==> preparing the generator's copy of the spec"
python3 scripts/prepare-spec.py "$SNAPSHOT" "$GEN_SPEC"

echo "==> generating types"
( cd repull && oapi-codegen -config cfg-types.yaml "$GEN_SPEC" )

echo "==> generating client"
( cd repull && oapi-codegen -config cfg-client.yaml "$GEN_SPEC" )

echo "==> go mod tidy"
go mod tidy

echo "==> go build"
go build ./...

echo "==> go vet"
go vet ./...

echo "==> done"
