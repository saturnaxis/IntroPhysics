# IntroPhysics v1.4.06 media staging

Baseline: a4a9662066ef7a0b4ba8420dd64e9e8f95f539fa. Publication files are exact approved bytes. M02 source is an editing reference only; never regenerate over the approved PNG. Run editing scripts in disposable copies, not the publication directory. M03 and M01b scripts also must not replace approved assets without hash verification.

Three unmodified donor assets are not included: see DONOR_ASSETS.json. They are retrievable through the GitHub connector but unavailable in the local container. Their Git blob SHA-1 values are not SHA-256 hashes. Retrieve from the pinned donor commit, verify byte size and Git blob hash before integration.

## Staging without a development build

1. Extract ZIP locally and run `sha256sum -c SHA256SUMS` from the extracted directory (or use Python hashlib on Windows).
2. Before pushing anything, inspect all repository workflow triggers, including push branch filters, pull_request, create, and workflow_run. Do not assume [skip ci] suppresses every event. If an isolated branch push cannot be confirmed safe, keep files local and stop.
3. Once confirmed safe, create an isolated branch from the exact baseline, e.g. `staging/v1.4.06-media`, not development or main. Upload the extracted directory under `Design/media-staging/v1.4.06/` using one commit with message `Stage approved v1.4.06 media [skip ci]`. Do not open a PR yet. Do not upload the ZIP itself. Do not merge or dispatch workflows.
4. Supply the staging commit SHA for read-only verification. Verify each staged file against SHA256SUMS and verify donor blobs before creating the final integrated development tree. Do not publish staging directory as instructional media. Preserve the existing validation gates and use one normal development build after integration.

No repository changes were made by package preparation.
