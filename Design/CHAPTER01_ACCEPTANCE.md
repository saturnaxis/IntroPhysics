# Chapter 1 acceptance audit — v1.0.31

Status: source and isolated browser regression passed; rendered acceptance pending. Baseline v1.0.30. Reviewed CHAPTER01_LAYOUT_AUDIT.md and CHAPTER01_SCIENCE_AUDIT.md. No verified new source defect requiring instructional changes was identified in the available checks.

## Repeated checks
- check_book.py: 14 active chapters, 21 existing candidates, zero new; rendered checks not run.
- Python unittest discovery: six passed.
- Node test_chapter01_science.js: 6653 assertions passed.
- audit_chapter01_layout.py: 128 passed, zero failures and JavaScript errors; isolated standalone and fixed-height srcdoc fixtures at 320/600/800/1920 px in both themes. Not a hosted browser audit.
- Chapter 1 notebook schema validated.

## Hosted evidence and blockers
The web retrieval of https://saturnaxis.github.io/IntroPhysics/Chapter01/units-and-measurement.html returned an older representation containing narration, PhET, original OpenStax figure and outdated hydrogen diameter. Current source has the corrected hydrogen diameter and revised media. This retrieval cannot establish current deployment version or whether the crawler snapshot is stale. Direct HTTP probe failed DNS resolution. JupyterBook CLI unavailable locally. No actual generated HTML or hosted browser interaction verified in this pass. External links, creator attribution completeness, official video titles, caption availability, playback and Jensen Huang quotation remain unverified. Do not change source to match the older snapshot.

## Author acceptance checklist
- Confirm successful Pages deployment of the current Chapter 1 revision with strict rendered-media gate and verify the deployed version or deployment commit. This checklist originally targeted v1.0.31; repeat it for the latest release during v1.0.32.
- Confirm Figures 1.1–1.5 load, including all 11 revised SVG variants; labels, numbering, credits and captions remain visible in static-first tabs.
- Test eight activities: new-tab links open rather than download; controls and reset work; compact embedded and centered standalone layout, filled Explore diamond, no clipped focus or right border; tab activation, iframe height and theme synchronization.
- Check phone, tablet, desktop and wide desktop, both themes; full keyboard traversal, touch targets, contrast and mathematical rendering.
- Check four Watch videos, creator and credit links, playback and captions; seven checkpoint disclosures and four worked examples. Confirm external link inventory and quotation attribution or record exceptions.

- Confirm Section 1.6 has its normal heading background, the readable concise Python margin note, visible verification code/output and the Preparing Your Homework cross-reference. Confirm the Preamble guide is navigable, its reciprocal Section 1.6 link and primer anchors resolve, its mathematical narrative and native Python cell render and launch in Colab, and the public book only refers students to D2L for the template.

Record author-confirmed observations and any exceptions before v1.1.00. Update [DEVELOPMENT_NARRATIVE.md](DEVELOPMENT_NARRATIVE.md) with the accepted milestone and evidence before publication. Strict gates unchanged. No agentic handoff, deployment or milestone publication.
