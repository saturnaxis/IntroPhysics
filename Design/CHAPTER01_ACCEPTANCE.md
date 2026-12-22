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

## v1.0.32 — Chapter 1 and Preamble acceptance review (2026-12-22)

**Status: acceptance pending.** The source baseline was reconstructed through v1.0.31.06 and every file in its changed-files archive matched before editing. The actual deployed page was inspected, but it does not represent the latest baseline: the Chapter 1 page includes the v1.0.31.05 Python margin note, while the new Preamble guide URL returns GitHub Pages 404, its navigation item and reciprocal Section 1.6 link are absent, and the primer lacks the new explicit labels. No deployment commit was established. Do not infer that the current source is defective from that older deployment or claim acceptance of the revised release.

### Actual hosted browser observations

Tested the live Chapter 1 at https://saturnaxis.github.io/IntroPhysics/Chapter01/units-and-measurement.html and the six existing Preamble pages at a desktop viewport of 1363 × 936 CSS px (content area narrower than viewport).

| Area | Observed result |
| --- | --- |
| Chapter navigation / figures | Chapter sections and the 14 chapter links present. Five native figure numbers and captions present; Figure 1.1 loaded, all eleven local SVG variants loaded and had alt text. Static-first tab configuration verified; Length/Mass/Time and four Interactive tabs selectable; figure captions retained. |
| Activities | All eight iframe titles and direct links present; direct links match iframe URLs, target a new tab, have appropriate rel and no download attribute. Actual significant-figures direct link opened the standalone page rather than downloading. Seven controls changed their output and reset with keyboard activation; significant-figures output and digit display were blank in both the embedded and standalone page. Its directly referenced JavaScript URL returned a live GitHub Pages 404. |
| Iframe/theme/layout | The eight frame heights varied with content; tab activation populated visible activities. Dark mode propagated to all eight frame documents. No document/body horizontal overflow observed for the seven working activities at this viewport; blank significant-figures page cannot establish its layout. Neither full responsive breakpoints nor all focus and contrast combinations were tested. |
| Checkpoints and examples | All seven Check your reasoning and four Show worked solution disclosures initially collapsed and opened using Enter. MathJax produced 290 containers in the chapter DOM before disclosure testing; six published code results matched current source. This is not inspection of every rendered expression. |
| Section 1.6 | Heading initially transparent, but navigating to the section fragment reproduced gold fill (light RGB 243,207,149; dark RGB 103,92,4). The computed rules showed the PyData :is() selector outranked the custom selector. The Python margin note paragraph used 16.8 px type and left alignment; its direct Colab link was present. |
| Videos | Four actual YouTube player titles loaded: What's Inside a Smartphone? (Branch Education), The Essence Of Science In 60 Seconds (Richard Feynman; uploader David Burton), The kg is dead, long live the kg (Veritasium), Significant Figures - A Fast Review! (The Organic Chemistry Tutor). Player controls visible; attempted playback did not reach elapsed time or a ready media state. Caption controls could not establish availability; no claim of playback, caption correctness or caption absence. |
| Preamble | Who Are These Notes For?, How to Cite and Reuse This Material, Computational and Writing Primer, Figures Primer (Matplotlib), Course FAQ, and Finding Your Path in Physics all opened at their established URLs. Existing primer headings and automatic section IDs present, with MathJax output; explicit v1.0.31.06 labels not present. Five career images loaded with useful alt text. The launch-menu screenshot loaded but its alt was a URL; two observed generated plot images had no alt. Figures primer had 12 code inputs and no observed output error. New Preparing Your Homework URL returned 404. |
| Colab / submission | Existing chapter's direct Colab URL present; actual Colab launch, editing/saving a private Drive copy, PDF workflow and D2L submission were not attempted. Private template remains outside the public source. |

### Corrections and external reference checks

- Publish the existing significant-figures script again (it is present in the reconstructed source, but unavailable from Pages). The ZIP explicitly carries this unchanged recovery dependency. Extend the rendered-media gate to check byte identity of all eight activity documents and their declared local script and stylesheet dependencies (including each activity's own script, bridge.js and layout.css), distinguishing missing source, missing publication and stale bytes. The script itself passes synthetic initialization, all eight selections, mathematical superscript, accessible digit classification and Reset checks. Its execution on the new hosted page remains to be verified.
- Correct the section-target selector to include the theme's .hN alternatives, matching the maximum class specificity of its :is() argument; the additional section selector then wins. No change to focus or navigation styling. Confirm both themes after deployment.
- Correct Figure 1.1's credit to the original publisher's full credit and link to the [ESA/Webb image record](https://esawebb.org/images/potm2308a/). Use that record's approximate distance, 27 million light-years, in the two occurrences of the example (distance estimates differ; previous 31 million was not an exact value). Image, native figure label, scientific context and other calculations unchanged.
- The GTC 2025 account in [Associated Press](https://apnews.com/article/457e9260aa2a34c1bbcc07c98b7a0555) supports the point about physical AI, friction, inertia and cause and effect, but not the precise original wording. Replace the unverified direct quotation with a concise attributed paraphrase linked to the report. Keep the Feynman lecture source link and identify the observed video uploader separately.
- The BIPM [SI Brochure](https://www.bipm.org/en/publications/si-brochure) and base-unit definitions for [second](https://www.bipm.org/en/si-base-units/second), [metre](https://www.bipm.org/en/si-base-units/metre), and [kilogram](https://www.bipm.org/en/si-base-units/kilogram) were retrieved; chapter constants and definitions agree. Retrieved the credited [OpenStax scope and scale](https://openstax.org/books/university-physics-volume-1/pages/1-1-the-scope-and-scale-of-physics), [OpenStax significant figures](https://openstax.org/books/university-physics-volume-1/pages/1-6-significant-figures), [BYJU's significant figures](https://byjus.com/chemistry/significant-figures/), [SciPy constants](https://docs.scipy.org/doc/scipy/reference/constants.html), [Caltech Feynman Lectures](https://www.feynmanlectures.caltech.edu/) and [Oregon LaTeX reference](https://pages.uoregon.edu/torrence/391/labs/LaTeX-cheat-sheet.pdf). These are public web retrieval checks, not comprehensive live click-through of every external link. Creator channel links, all ancillary Wikipedia links and full video captions/playback still require author confirmation.
- Add direct Colab links to the homework guide and existing primer and introductory page; do not depend on the toolbar being present. Use the existing local launch-menu screenshot and meaningful alt text instead of the remote URL and URL-only alt. Add MyST-NB image alt metadata to all eight static Matplotlib outputs in the Figures Primer, using the [documented cell metadata](https://myst-nb.readthedocs.io/en/latest/render/format_code_cells.html#images-and-figures); not a redesign or change to plot code. Recheck the rendered alt attributes after a real build.
- Require generated guide-to-Chapter/primer/FAQ link targets and Chapter-to-guide navigation, including real section fragment IDs for the four primer links and Section 1.6.

### Required author acceptance after deployment

Apply v1.0.31.06 first if not already applied (it includes the TOC change); apply v1.0.32, then confirm the successful workflow for the current source commit. Verify the guide and its four primer links, reciprocal Section 1.6 navigation and Colab copy workflow. Recheck the targeted heading in both themes and significant-figures activity/script in the embedded and standalone layouts. Verify the updated credits and introductory/Preamble alt text. Repeat phone/tablet/desktop/ultrawide checks, focus traversal, touch and contrast, native tabs, iframe resizing and captions, four videos' playback and captions, and outstanding external link checks or explicitly accept documented exceptions. Confirm that the new guide meets the intended homework and exam-preparation methodology. Record the author acceptance and current deployment evidence (or list expressly accepted exceptions) before setting VERSION to 1.1.00 or publishing a milestone. No author acceptance, deployment or milestone tag was performed in this release.

The Figures Primer's complete set of twelve code cells executed locally (Agg and HTML generation), but the hosted images observed were data-URI images without alt attributes, possibly animation frames. Static plot image metadata is a source improvement, not proof of alt text on animation frames or of all static outputs being visible. Include static plot outputs and accessible animation controls in the Preamble rendered review; where animation accessibility cannot be guaranteed, retain the static mathematical explanation and document the exception.

## v1.0.32.01 — Additional presentation acceptance checks

Author reported duplicate Search controls on the main page and a colored Chapter 1 Homework subsection heading. CSS hotfix only, preserving chapter content. After deploying the current release, verify explicitly:
- Homepage and Chapter 1: one visible Search under the logo on desktop while the primary sidebar is visible; collapse the sidebar to verify that the header Search returns. Check phone/tablet search, keyboard shortcut, dialog, results and normal sidebar/contents navigation.
- Follow Chapter 1 Contents links to Homework and Solving Problems in Physics in both themes, and load those fragment URLs directly. Native headings should have the normal page background before and after navigation. Confirm colored Watch, Explore, Checkpoint and exercise headers/focus remain unchanged.
- Complete the prior v1.0.32 acceptance checklist; this report does not establish acceptance of the current hosted build.

## v1.0.32.02 — Desktop header follow-up

The author's screenshot and an actual live homepage inspection confirmed the duplicate remains with v1.0.32.01 stylesheet applied. Its top search-only header is 64 CSS px high at the observed desktop size; the legacy checkbox does not exist, so the previous rule matched nothing. The corrected selector matches precisely the top header in the live markup, not the sidebar or the search form. It removes the full strip on desktop when the sidebar search is available, supporting hidden/squeezed states and an optional older-theme checkbox. Confirm after deploying v1.0.32.02 that the redundant strip and its blank space disappear, the under-logo search, Ctrl+K dialog, right Contents and article toolbar remain, and the header fallback works on mobile or collapsed/absent sidebar. The new CSS has not yet been verified in a deployed build; the current sidebar toggle did not visibly change state during the live inspection. Keep the previous acceptance requirements.

## Final author acceptance — 2026-12-22

**Accepted baseline: v1.0.32.02. Milestone: v1.1.00.** The author explicitly confirmed all eight final rendered criteria:

1. GitHub Actions deployment succeeds.
2. Duplicate top search bar is gone.
3. Section 1.6 and Homework headings have normal backgrounds.
4. All five figures and eight interactives display and function correctly.
5. Static-first tabs, direct links and responsive layouts work correctly.
6. Watch videos, checkpoints and worked examples render acceptably.
7. Preamble homework guide, primer links and Colab workflow work correctly.
8. Light/dark themes, keyboard access and mobile layouts are acceptable.

Earlier pending entries are historical. This closes the author acceptance gate; it does not claim independent verification of every external URL, video caption, exact hosted commit or complete WCAG conformance. No new hosted browser audit was performed during milestone packaging. The milestone commit must pass the unchanged deployment gates before publication.
