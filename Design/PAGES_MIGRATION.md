# Pages migration — v1.0.02

## Current milestone — v1.3.00

See [milestone acceptance](CHAPTER03_MILESTONE_v1.3.00.md) and [Chapter 4 handoff](CHAPTER04_HANDOFF.md). Earlier release-specific status and next-step statements are historical. Preserve accepted source and output hashes; narrowly authorized candidates may deploy for hosted review, but final acceptance is required for milestone publication. Figure typography targets are conditional on clearance and geometry preservation. Responsive code presentation uses width-dependent argument-boundary wrapping, not source reformatting. Preserve original copied code and the persistent Wrap icon preference. No blanket font changes or retrospective science edits.


1. In GitHub Settings → Pages → Build and deployment, select **GitHub Actions** as the source.
2. Inspect existing `.github/workflows/` on main. The supplied ZIP contains none; disable or remove old workflows that build/copy/deploy `docs/` or publish releases. Preserve unrelated workflows.
3. Upload this patch at repository root. Verify the Actions build and deploy jobs and the milestone job's minor-version skip message.
4. Verify the live home page, all chapter links and notebook launch links. Only after successful deployment, remove tracked `docs/` and `_build/` if present (e.g. `git rm -r --cached --ignore-unmatch docs _build` locally, then commit). Ignore rules do not untrack existing files. Do not remove source assets.

The workflow deploys on main pushes and manual dispatch. A version ending `.00` with chapter count 1–14 is the author's milestone acceptance signal; do not set it until acceptance. Existing tags are never moved. Full-source release attachments exclude generated directories and common narration audio formats; GitHub's automatic source links are separate. The workflow preserves existing notebook execution settings, including allow_errors=true, pending the planned validation release. No narration is disabled in this release. Existing remote workflow contents and hosted execution have not been verified. The build dependencies are inferred from the supplied config and notebook imports; only Jupyter Book and NumPy constraints are pinned initially. The first hosted build may expose dependency or external resource issues.

**Later status:** the author confirmed the v1.0.02 deployment on 2026-12-21 (see VERIFICATION.md). This is historical migration documentation, not current hosted acceptance; see DEVELOPMENT_NARRATIVE.md and the current milestone acceptance checklist.

Current milestone status: author accepted v1.0.32.02 on 2026-12-22; v1.1.00 source prepared. The workflow remains unchanged and must deploy the milestone commit successfully before creating its release.


**Current policy superseding historical automatic milestone publication:** v1.2.04.01 requires explicit manual publication authorization with exact accepted version and SHA. Main pushes and default manual dispatches deploy without publishing. See MILESTONE_RECOVERY.md.
