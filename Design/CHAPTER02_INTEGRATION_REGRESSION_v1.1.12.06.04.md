# Embedded interaction and security regression

## v1.1.12.06.04 — Embedded regression

Author directed that the isolated validation branch be skipped. Pinned hosted build and parsed/native rendering acceptance move to v1.1.12.07.01. Remove `.github/workflows/chapter02-integration-validation.yml` from the final candidate (explicit deletion instruction if previously applied); retain `tools/audit_chapter02_rendered.py`. Do not weaken main deployment gates.

All 32 synthetic same-origin browser fixtures attempted in four independent activity batches (320, 375, 768, 1200 CSS px, light/dark). Every navigation failed with ERR_BLOCKED_BY_ADMINISTRATOR before page execution. No embedded behavioral passes claimed. Runner uses iframe/link markup extracted from actual notebook and actual repository assets via Playwright route fulfillment, not native rendered tabs. Its state marker tests frame persistence, not full scientific state; scrolling is programmatic, not physical touch. Run again in unrestricted browser and supplement with actual rendered book, real input state, keyboard traversal, touch scrolling, resize and child-message security checks. Runner checks explicit theme precedence, parent height rejection for wrong origin/source and negative/nonfinite height, and link attributes; these assertions were not reached.

Static bridge review: parent checks origin, message type, marked frame source, finite positive height and visible width, clamps height to 10000; child checks origin, parent source and message type, accepts only light/dark theme. Runtime security and sizing remain pending. No implementation defect established. No notebook, asset, VERSION or workflow edits. Source validation: 14 active chapters, 18 inherited candidates, 0 new; rendered links not checked. Previous 67 author confirmations retained. Full pinned build, parsed metadata, native numbering, actual iframe communication, responsive sizing, theme propagation, tab state, keyboard and physical scrolling remain mandatory hosted gates.

Next: v1.1.12.06.05 repository continuity and final integration review; then v1.1.12.07 candidate and v1.1.12.07.01 hosted acceptance. No deployment or consolidation.
