# v1.4.00.02 — staged development preview

Baseline 7be37b514b01c0ca8c9a0e387b3e7c7fa5467954. Public VERSION remains 1.4.00. Development pushes build a non-publishing artifact using the existing strict checks. Preview configuration is applied only after source validation. No Pages permissions or deployment jobs are granted. Production workflow remains unchanged.

The assembly helper preserves every production file outside the reserved preview directory and requires preview provenance. Live publishing is intentionally gated on author authorization and verified Pages configuration. Before activation, use a single shared publisher concurrency group, trusted production artifact or generated gh-pages baseline, verify exact source and latest branch heads, and retain production bytes on preview updates. Never deploy a preview-only artifact. Main workflow must be coordinated before activating publishing, since its current whole-site deployment would erase preview. No administrative changes or live deployment authorized.

Next: validate artifact and assembly, obtain explicit authorization for publishing and necessary main workflow changes; then complete .03 caching and .04 promotion acceptance. No additional infrastructure subrelease required.

Hosted run 52838377516 passed book build and rendered checks but failed identification on index.html. Corrective implementation handles omitted closing tags, preserves redirect targets and adds focused HTML/assembly tests before the next build. Publishing remains disabled pending successful hosted evidence.
