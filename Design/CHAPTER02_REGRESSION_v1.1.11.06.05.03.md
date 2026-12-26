# v1.1.11.06.05.03 — Projection contrast correction

Public VERSION remains 1.1.10. Only products JS stroke-opacity changed from .48 to .70. Light contrast 2.323 → 3.429; dark 2.431 → 3.691 against actual computed body backgrounds. Primary vector paths remain opaque above projection. No scientific or layout changes.

Fresh tests: node tools/test_chapter02_products.js (13,367 product and 2,168 grid assertions); python tools/test_chapter02_products_batch051.py 375 light and dark (both passed); python tools/test_chapter02_projection053.py (both themes, positive extension, negative projection and zero projection passed). Computed contrast does not establish all pixel-level overlap contrast. Targeted author visual acceptance pending. Remaining .05.02 gates retained for .05.04, including iframe continuity, sustained frame delivery, exhaustive editing, scrolling, keyboard and rendered clearance. No deployment or integration.
