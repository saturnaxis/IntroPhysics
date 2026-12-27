#!/usr/bin/env bash
# Called only by the explicitly authorized, successfully deployed main job.
set -euo pipefail
version=$(python tools/release_version.py)
[[ "$version" =~ ^1\.([1-9]|1[0-4])\.00$ ]] || { echo 'Not a chapter milestone'; exit 1; }
[[ "$version" == "$ACCEPTED_VERSION" && "$GITHUB_SHA" == "$ACCEPTED_SHA" && "$(git rev-parse HEAD)" == "$GITHUB_SHA" ]] || { echo 'Accepted version or exact source mismatch'; exit 1; }
tag="v$version"
# Refresh remote tags without force; a conflicting local tag also fails closed.
git fetch origin --tags
if git show-ref --verify --quiet "refs/tags/$tag"; then
  test "$(git rev-list -n 1 "refs/tags/$tag")" = "$GITHUB_SHA" || { echo 'Tag points to another commit; refusing to move it.'; exit 1; }
else
  git tag "$tag" "$GITHUB_SHA"
  git push origin "refs/tags/$tag"
fi
# Verify the remote tag (peeled for annotated tags) before release operations.
remote=$(git ls-remote origin "refs/tags/$tag" "refs/tags/$tag^{}")
remote_sha=$(printf '%s\n' "$remote" | awk -v ref="refs/tags/$tag" '$2==ref {base=$1} $2==ref"^{}" {peeled=$1} END {print (peeled ? peeled : base)}')
test "$remote_sha" = "$GITHUB_SHA" || { echo 'Remote tag mismatch'; exit 1; }
# A successful lookup is idempotent. Any other lookup failure except HTTP 404 is fatal.
if result=$(gh api "repos/$GITHUB_REPOSITORY/releases/tags/$tag" 2>&1); then
  echo 'Release already exists; no changes made.'
  exit 0
elif [[ "$result" != *'HTTP 404'* ]]; then
  printf '%s\n' "$result" >&2
  exit 1
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python tools/release_version.py --notes > "$work/release-notes.md"
python tools/milestone_archive.py "$GITHUB_SHA" "$version" "$work/IntroPhysics-$tag-source.zip"
gh release create "$tag" "$work/IntroPhysics-$tag-source.zip" --verify-tag --title "IntroPhysics $tag" --notes-file "$work/release-notes.md"
