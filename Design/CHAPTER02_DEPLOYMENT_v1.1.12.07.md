# v1.1.12.07 — Cumulative deployment candidate

Apply the root-relative ZIP over the last uploaded v1.1.10.07.03 candidate. Public VERSION remains 1.1.10. No official release or consolidation. The author skipped isolated validation; do not upload its workflow. If already present, manually delete `.github/workflows/chapter02-integration-validation.yml` only. Retain pages.yml, reading-validation.yml, rendered audit and embedded regression scripts.

Fresh tests: 14 chapters, 18 inherited source candidates, zero new; four scientific suites (207556 assertions plus distance cases); Python 35 passed, 5 skipped; four-cell integration audit passed, conceptual 4893 and examples 5188 unchanged under corrected classifier. All 67 historical standalone confirmations retained. Pinned build, parsed metadata and actual embedded browser checks remain pending; previous 32 embedded attempts blocked. No accepted baseline replacement. See CHAPTER02_HOSTED_ACCEPTANCE_v1.1.12.07.01.md. Review standard Actions run and exact commit; run retained audits against matching rendered build separately. No deployment initiated.

Archive comparison uses reconstructed consolidated tree overlaid with exact last-upload candidate archive, not a live Git checkout. Deletion manifests from earlier releases are not replayed; inspect actual Git diff before committing.
