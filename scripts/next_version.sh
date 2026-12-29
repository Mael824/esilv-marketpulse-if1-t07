#!/usr/bin/env bash
# Print the next SemVer tag, or nothing when no feat or fix was added.
set -euo pipefail

last_tag=$(git describe --tags --abbrev=0 --match "v*" 2>/dev/null || echo "v0.0.0")

if [ "$last_tag" = "v0.0.0" ]; then
    messages=$(git log --no-merges --format="%s")
else
    messages=$(git log --no-merges --format="%s" "$last_tag..HEAD")
fi

IFS=. read -r major minor patch <<< "${last_tag#v}"

if grep -qE "^[a-z]+(\(.+\))?!:" <<< "$messages"; then
    echo "v$((major + 1)).0.0"
elif grep -qE "^feat(\(.+\))?:" <<< "$messages"; then
    echo "v$major.$((minor + 1)).0"
elif grep -qE "^fix(\(.+\))?:" <<< "$messages"; then
    echo "v$major.$minor.$((patch + 1))"
fi
