#!/usr/bin/env bash
# Fails if any file under the given directory, other than console/, registers a
# service worker. A worker scoped to / would cover the console's origin.
# Run before the console is unpacked.
set -euo pipefail
root=${1:?usage: check-no-service-worker.sh <site dir>}
found=$(grep -rIl 'serviceWorker\.register' "$root" --exclude-dir=console || true)
if [ -n "$found" ]; then
  echo "serviceWorker.register outside console/:" >&2
  echo "$found" >&2
  exit 1
fi
echo "no service worker registered outside console/"
