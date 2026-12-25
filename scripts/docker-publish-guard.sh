#!/usr/bin/env bash

# Decides whether a docker-build job may publish the mutable `master*` tags.
#
# Concurrency serializes the master matrix per preset, but it does not order
# the runs that enter it: if push A's change-detection job is slow and push B's
# is fast, B acquires the lock and publishes, then A acquires it and
# republishes `master`, `master-dev`, ... from the older commit. Comparing the
# building SHA against the branch tip at that point rejects A.
#
# Only master publishing is gated. Release branches and pull requests build
# with --load and move no mutable tag, so they always proceed.
#
# Usage: docker-publish-guard.sh <event_name> <ref> <sha> <tip_sha>
# Emits: PUBLISH=true|false

set -euo pipefail

EVENT_NAME="${1:?usage: docker-publish-guard.sh <event_name> <ref> <sha> <tip_sha>}"
REF="${2:-}"
SHA="${3:-}"
TIP_SHA="${4:-}"

PUBLISH="true"
if [ "$EVENT_NAME" = "push" ] && [ "$REF" = "refs/heads/master" ]; then
  if [ -z "$SHA" ] || [ -z "$TIP_SHA" ]; then
    # An unresolvable tip (network failure, empty ref) must not silently
    # degrade into publishing from a possibly stale commit.
    echo "Could not compare the building SHA against the master tip" >&2
    exit 1
  fi
  if [ "$SHA" != "$TIP_SHA" ]; then
    PUBLISH="false"
  fi
fi

printf 'PUBLISH=%q\n' "$PUBLISH"
