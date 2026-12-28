# Recovering the accepted v1.1.00 release

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


The Pages workflow publishes milestones only after successful build and deployment. The reported failure occurred in the subsequent archive step. Do not rerun the old workflow expecting a different result. The hotfix uses a commit-specific archive filter, including for historical commits without export-ignore attributes.

After merging the hotfix, use a clean local clone with Git, Python and authenticated GitHub CLI. First inspect the failed workflow run and confirm its exact head SHA, successful build and deploy jobs, and author acceptance. If either gate failed, stop and resolve it before publication. Do not use the current minor-release HEAD as the milestone target.

```bash
# Bash; replace the placeholder with the verified full SHA from the milestone run.
set -euo pipefail
sha='REPLACE_WITH_VERIFIED_MILESTONE_SHA'
tag=v1.1.00
git fetch origin main --tags
git merge-base --is-ancestor "$sha" origin/main
test "$(git show "$sha:VERSION")" = 1.1.00
# Refuse to move any existing tag (including annotated tags).
if git show-ref --verify --quiet "refs/tags/$tag"; then
  test "$(git rev-list -n 1 "$tag")" = "$sha"
fi
# If a release already exists, stop and inspect its assets manually.
if gh release view "$tag"; then
  echo 'Release exists; inspect it before proceeding.'
  exit 1
fi
python tools/milestone_archive.py "$sha" 1.1.00 "/tmp/IntroPhysics-$tag-source.zip"
git show "$sha:Design/CHANGELOG.md" > /tmp/milestone-changelog.md
python -c 'import re; from pathlib import Path; s=Path("/tmp/milestone-changelog.md").read_text(); print(re.search(r"^## v1\.1\.00 — [^\n]+\n.*?(?=^## |\Z)",s,re.M|re.S).group(0).strip())' > /tmp/milestone-notes.md
# Recheck remote tag immediately before publication.
git fetch origin --tags
if git show-ref --verify --quiet "refs/tags/$tag"; then
  test "$(git rev-list -n 1 "$tag")" = "$sha"
else
  git tag "$tag" "$sha"
  git push origin "refs/tags/$tag"
fi
gh release create "$tag" "/tmp/IntroPhysics-$tag-source.zip" --verify-tag --title "IntroPhysics $tag" --notes-file /tmp/milestone-notes.md
```

Never force-push a tag or overwrite an existing release asset without explicit review. The historical archive intentionally contains the historical workflow, not the later hotfix. Future milestones use the corrected workflow. Confirm the release asset and tag after publication.


## Current publication procedure (v1.2.04.01 onward)

The historical recovery procedure above is for the original v1.1.00 incident only. For ordinary development, push to main or manually run the Pages workflow with publication disabled (default). A skipped milestone job is expected. For a new accepted milestone, first verify the consolidated main commit and author acceptance. In Actions > Build and deploy IntroPhysics > Run workflow, select main, enable publish_milestone, enter the exact accepted VERSION and full commit SHA, then run. The build and deployment must succeed before publication. If main advances before dispatch, the SHA mismatch prevents publication; verify the intended source before retrying. Existing releases are not overwritten; inspect their assets separately if recovery is needed. Never delete or move an accepted tag to resolve a conflict. A failed publication can occur after a successful Pages deployment.


## Future milestone closure procedure

Milestone closure requires explicit author acceptance, exact consolidated commit SHA, successful build and Pages deployment, immutable remote tag pointing to that SHA, and a published non-draft/non-prerelease GitHub Release with nonempty notes and both uploaded nonempty source and cumulative changed-files ZIP assets. Record workflow run URL, SHA, tag, release URL and asset evidence in VERIFICATION.md before closing the milestone or starting the next chapter. Ordinary pushes and default dispatches remain nonpublishing; skipped publication is not closure. For new milestones the publisher derives the delta from the previous milestone tag (which must exist, have the expected VERSION and be an ancestor); deletions are listed in MILESTONE-DELETIONS.txt when present. Existing incomplete releases fail verification without mutation; repair manually with explicit authorization and reverify. The API gate checks metadata and asset presence, not downloaded asset hashes; retain local archive verification and author review of notes and assets. Do not retrospectively modify accepted releases. Author reports v1.3.00 manually published before Chapter 4 commits; remote evidence not independently inspected.

After explicit publication dispatch, inspect the milestone job result. A failed job after deployment leaves publication pending. For manual recovery, verify the same metadata, remote tag and exact deployment evidence; do not move tags or overwrite assets without approval.
