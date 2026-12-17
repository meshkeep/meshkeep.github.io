#!/usr/bin/env bash
# Downloads the console archive named in a lock file, checks its SHA-256 and
# unpacks it. Fails, leaving nothing unpacked, on a missing lock, a malformed
# line, a missing release, a different hash or an unsafe archive.
#
#   fetch-console.sh <console.lock> <destination dir>
#
# The lock is one line: "<app tag> <sha256>", for example
# "fieldtest-v0.1.0 <64 hex digits>". The archive is
# meshkeep-console-<tag>.tar.gz in that meshkeep-app release. Needs gh and GH_TOKEN.
set -euo pipefail
lock=${1:?usage: fetch-console.sh <console.lock> <destination dir>}
dest=${2:?usage: fetch-console.sh <console.lock> <destination dir>}
repo=${CONSOLE_REPO:-meshkeep/meshkeep-app}

[ -f "$lock" ] || { echo "$lock is missing" >&2; exit 1; }
read -r tag sha extra < "$lock" || true
if [ -n "${extra:-}" ] || ! [[ "${tag:-}" =~ ^fieldtest-v[0-9]+\.[0-9]+\.[0-9]+$ ]] || ! [[ "${sha:-}" =~ ^[0-9a-f]{64}$ ]]; then
  echo "$lock must be one line: <fieldtest-vX.Y.Z> <64 lowercase hex digits>" >&2
  exit 1
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
file="meshkeep-console-$tag.tar.gz"
gh release download "$tag" -R "$repo" -p "$file" -D "$work" \
  || { echo "release $tag of $repo has no $file" >&2; exit 1; }
got=$(sha256sum "$work/$file" | cut -d' ' -f1)
if [ "$got" != "$sha" ]; then
  echo "SHA-256 mismatch for $file: lock has $sha, download is $got" >&2
  exit 1
fi

# Entries must stay inside the destination.
if tar -tzf "$work/$file" | grep -Eq '(^/|(^|/)\.\.(/|$))'; then
  echo "$file has an absolute or parent path" >&2
  exit 1
fi
# No links: the build is plain files.
if tar -tvzf "$work/$file" | grep -Eq '^[lh]'; then
  echo "$file contains a symbolic or hard link" >&2
  exit 1
fi
mkdir -p "$work/out"
tar -xzf "$work/$file" -C "$work/out" --no-same-owner --no-same-permissions
[ -s "$work/out/index.html" ] || { echo "$file has no index.html at its root" >&2; exit 1; }
mkdir -p "$dest"
cp -R "$work/out/." "$dest/"
echo "console $tag ($sha) unpacked into $dest"
