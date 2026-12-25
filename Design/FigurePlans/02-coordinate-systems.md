# Coordinate-system figure implementation contract — v1.1.09.01

## v1.1.09 — Accepted coordinate figure consolidation

Accepted source: v1.1.09.08.12; read-only acceptance v1.1.09.09. Author confirmed all seven corrective checks and successful GitHub Actions deployment; previous visual checklist confirmed nine visual items and workflow for .11. The corrective confirmation resolves the Plotly and continuity items. The prior acceptance determination records 12/12 original and 7/7 corrective criteria as author-confirmed. No independent latest workflow log or interactive browser inspection was supplied. Historical pending statements are superseded by this record, not erased.

Preserve accepted notebook bytes, all figures, MP4s/posters, GIFs, donor notebook, executable helpers, README and publication workflows. Figures 2.13 and 2.14 remain separately numbered; alias compatibility is deferred until an isolated pinned-Sphinx fixture verifies both numrefs, fragment targets and downstream numbering. Five dependency skips, 18 inherited source candidates, inherited Chapter 1 warnings and Chapter 10 rendered-link candidate remain backlog. No fresh full build or Manim render. No deployment, tag or official release. Next: v1.1.10.01 read-only inventory of Figures 2.15–2.21.

See [remaining figure roadmap](02-remaining-figures.md).


Baseline: consolidated v1.1.08, accepted Figures 2.1–2.9. Inventory only; no notebook, artwork, code, CSS, dependency or workflow edits. Baseline numbers below identify original figures, not future display numbers.

## Source inventory and exact geometry

All five source figures use figure-md with remote OpenStax images and credit to [University Physics Volume 1, section 2.2](https://openstax.org/books/university-physics-volume-1/pages/2-2-coordinate-systems-and-components-of-a-vector). Notebook cells are zero-indexed. Source supplies symbolic geometry, not numerical endpoints; the proposed numeric fixtures below are illustrative authoring choices, not measurements of the original artwork.

| Baseline | Cell | Native label | Existing image resource suffix | Proposed exact fixture |
|---|---:|---|---|---|
| 2.10 | 34 | direction-angle-example | eb970e1cd57a07708af29926fa26b13130a5b9d9 | O=(0,0), P=(4,3), A=5, theta=atan2(3,4)=36.86989765 deg |
| 2.11 | 36 | quadrant-example | 6e4ad23b01d9e5a0e71a1771bd115eb0c27a0af8 | (4,3),(-4,3),(-4,-3),(4,-3), all length 5 |
| 2.12 | 39 | polar-example | d52e90433c55249e42bad2bef3e25ba3f750d7f6 | P=(4,3), r=5, phi=atan2(3,4); rhat=(4/5,3/5), that=(-3/5,4/5) |
| 2.13 | 42 | 3D-Cartesian-example | 21208e1086f8fd4a78fb383c3024ea799cfbf467 | i=(1,0,0), j=(0,1,0), k=(0,0,1); i cross j=k |
| 2.14 | 42 | 3D-components-example | db29da782127346b7d812d2a3649319eae457d84 | O=(0,0,0), X=(4,0,0), XY=(4,3,0), P=(4,3,2); norm=sqrt(29) |

2.10: retain signed scalar versus vector-component distinction. Tabs: (a) vector and angle from +x, (b) horizontal component O→(4,0), (c) vertical component (4,0)→P and completed triangle, (d) animated construction. Equal aspect, identical limits, fixed angle arc, open arrowheads, exact endpoints. General non-origin formula remains in prose; do not confuse position with displacement. No units invented.

2.11: one compact equal-scale four-quadrant plot. Principal inverse tangent angles +36.8699, -36.8699, +36.8699, -36.8699 degrees respectively; standard angles 36.8699,143.1301,216.8699,323.1301. Distinguish signed principal angle from positive reference angle. For II and III add 180 degrees to principal value, IV add 360 only when nonnegative convention required. Axis and zero-vector exceptions remain in prose. Do not label all angles as acute.

2.12: tabs (a) point and radius/azimuth from fixed +x, (b) Cartesian projections x=r cos(phi), y=r sin(phi), (c) local radial and transverse unit directions at P, (d) animated construction. Same scale and endpoint as 2.10. Unit arrows length 1, dot=0, determinant=+1. Transverse direction is increasing phi, not the y component. Compass optional only if it clarifies the reference axis; no implied geographic coordinate system. At r=0 angle undefined. GIF reveals geometry without moving the physical point or implying time-dependent motion.

2.13–14: propose one native numbered figure after the magnitude equation, with tabs (a) right-handed axes and unit vectors, (b) component box and resultant, (c) Manim animation. Retain introductory prose and equations; replace both old figure lead-ins with explicit references to the appropriate tabs. Use positive z upward, common orthographic camera, proportional axes, consistent labels, transparent ground plane and dashed projections. Steps X−O=(4,0,0), XY−X=(0,3,0), P−XY=(0,0,2), sum=(4,3,2). Unit basis arrows distinct from dimensional components; no claim all vectors have positive components. Filled conical heads in 3D, exact tips, shaft ends at cone base. Keep camera fixed during construction; optional final rotation only after complete geometry. No redraw authorized in .01.

## Donor inspection and provenance

Inspected rendered [CollegePhysics Chapter 2](https://saturnaxis.github.io/CollegePhysics/Chapter03/2D-kinematics.html#vector-addition-and-subtraction-graphical-methods). Section 2.2.2 has static and animated head-to-tail tabs (donor Figures 2.5–2.6) with 9 east and 5 north; resultant sqrt(106), atan2(5,9). Section 2.3.1 Figure 2.10 exposes Matplotlib code with dx=4, dy=8, FancyArrowPatch, Arc, glue and closed figure. Adapt progressive disclosure and reproducible code, not donor numerical values or separate numbering. Rendered donor evidence only; raw donor notebook/directive nesting and GIF generator not inspected. No donor assets copied. New artwork credit: IntroPhysics (original reproducible artwork); instructional concept adapted from OpenStax University Physics Volume 1 section 2.2; note CollegePhysics construction approach in authoring provenance. Preserve original creator and source-specific attribution if actual artwork is reused; verify license and source figure identifier before copying. Original remote artwork not visually inspected in this inventory.

## Numbering and references

Source scan of Chapter*/Preamble Markdown and notebooks found each of the five exact labels only in its defining directive. External bookmarks and Design links still matter. Keep 2.10–2.12 labels exactly. Proposed combined figure canonical label 3D-Cartesian-example, with 3D-components-example as an additional native target on the same figure (not a second numbered figure). Existing etamu-tab-figure accepts only label and caption; alias support is not established. Before merge, prototype explicit additional target or minimal backward-compatible alias option, verify both HTML fragment IDs and numref resolution to the same figure in a real Sphinx build; if unsuccessful retain two figures pending author decision. Do not use an unverified raw HTML anchor as a numref substitute. Expected merge shifts baseline 2.15–2.21 to 2.14–2.20; audit all downstream captions, prose references, links, Design inventories and source regression contracts by label, not global text replacement. Preserve first nine figure numbers. No renumbering in .01.

## Author-rendered Manim workflow

Reuse accepted tools/manim/Vectors_manim.ipynb and vector_relations_manim.py conventions as reference. .06 creates separate Colab notebook and reproducible scene source outside book dependencies. Storyboard: establish right-handed axes and unit basis; show P and its projections; draw x step, then y step, then z step; reveal resultant O→P and component sum; hold final frame for poster. Optional camera turn only after hold, return to canonical view for final poster. Proposed 1920x1080, 60 fps, white background, H264 MP4, no audio; author renders in Colab and returns MP4 plus source/manifest. .07 inspect sampled frames, exact endpoints, label visibility, duration, codec, poster correspondence, then integrate static-first native tab with controlled HTML5 video, no autoplay/loop, accessible description and fallback. Keep Manim out of build requirements. Do not claim animation rendered until author returns assets.

## Serial implementation and gates

.02 Cartesian tabs/GIF; .03 quadrant diagram; .04 polar tabs/GIF; .05 combined static 3D figure and alias/numbering validation; .06 Colab authoring notebook; .07 author-rendered video integration; .08 cumulative regression candidate; .09 hosted acceptance (read-only). Each stage preserve accepted examples, checkpoints and computational outputs. Mouse-pointer verification plots remain unchanged unless separately authorized. Test equal scale, endpoint closure, orthogonality, angle conventions, GIF frame consistency, alt/caption/credit, native labels, static-first tabs, mobile and keyboard use, light/dark readability, parsed caption counted once, all 180 worked examples and 14 active chapters. Strict existing gates remain. No deployment or consolidation authorized.


### v1.1.09.06 status

Serial .02 Cartesian static tabs/GIF; .03 quadrant diagram; .04 polar static tabs/GIF; .05 separate 3D static replacements retain both labels because local Sphinx alias verification unavailable; .06 Colab authoring notebook and scene. GIFs use discrete progressive stages with held final stage. Manim not rendered locally. Combined figure and video integration pending alias verification and author assets. No accepted computational cells changed. Next .07 author render review and integration.


### v1.1.09.07 — Author-rendered animation integration

Author corrected render integrated byte-identically: H.264 1920×1080, 60 fps, 17 s. Final poster and nine sampled frames reviewed; z label visible, resultant label separated, basis labels present. Figure 2.14 static-first tabs retain original label; Figure 2.13 remains separate pending native alias verification. Hidden glue cell follows accepted Figure 2.4 pattern. Existing computational cells and outputs unchanged. Hosted glue, playback, numbering, metadata and mobile checks pending; next v1.1.09.08.

### v1.1.09.08 — Coordinate-system deployment candidate (merge deferred)

Reconstructed consolidated v1.1.08 and applied .09.01, .09.01.01, .09.06 and .09.07 in order. Sphinx/docutils integration cannot be exercised locally (Sphinx unavailable). The existing etamu-tab-figure directive registers a single label; no unverified alias or raw HTML anchor is introduced. Keep Figure 2.13 (3D-Cartesian-example) separate from Figure 2.14 (3D-components-example, static and animated tabs). Both native labels and all 24 explicit labels in the Chapter 2 inventory retain their original order; no downstream renumbering. Source scan of chapter notebook Markdown found no explicit ref/numref to either 3D label or hard-coded Figure 2.10–2.21 references. External bookmarks still matter. The three-tab merge is deferred, not accepted or completed. A real Sphinx fixture must establish both fragment IDs and both numref results on one numbered figure before any merge; then audit subsequent numbering and parsed metadata. No extension or validation gate changes in this candidate.

All 24 pre-existing code cells (including prior glue) match consolidated v1.1.08 exactly; one new hidden video glue cell. Corrected geometric problem paragraph remains continuous. Uploaded corrected MP4, poster and Manim source match repository assets byte-for-byte. Notebook schema valid. README, dependency pins and workflows unchanged. Local regression: 51 Python tests, 46 passed and five skipped; three JavaScript suites passed (6,653 science assertions plus control checks); 14 active chapters, 18 inherited source candidates, zero new. Chapter 2 source classification: conceptual 4591, examples 5133, checkpoints 298, assignments 765, reference 312, 13 examples. Parsed hosted classification remains authoritative. No local full HTML build or native glue/alias verification.

Next v1.1.09.09 read-only hosted acceptance: verify exact source version, successful build/deployment, Figures 2.10–2.12 static/GIF tabs, Figure 2.13 basis, Figure 2.14 static/video tabs, both native targets and unchanged downstream numbering, video playback/poster, mobile/keyboard/light-dark readability, all 13 Chapter 2 examples and prior outputs, all 14 parsed metadata comparisons and 180 book examples. Record separate-figure fallback explicitly; do not mark merge accepted. No deployment, consolidation or handoff performed.

### v1.1.09.08.01–03 corrective cycle
Author requested linked OpenStax attribution, continuous GIF drawing, closer transverse label, and readable 3D static geometry. Seven missing section links added (Figures 2.8–2.14); Figures 2.4–2.6 already linked, Figure 2.7 original author artwork. Cartesian/polar GIFs use 20 fps progressive component growth, white backgrounds and open heads. Basis grid spans 1.25 units rather than 5; component figure spans 4.8 units with filled conical heads, larger labels and white panes. Both native 3D labels remain separate pending Sphinx alias verification. Existing Manim video/poster unchanged; dark Manim-only style and smooth head growth are next .08.04–05, followed by author rendering. Hosted acceptance remains pending.


### 1.1.09.08.05 — Manim authoring handoff

v1.1.09.08.04–05: reusable Manim-only charcoal palette and progressive shaft/conical-head geometry; revised CartesianComponents Colab authoring scene with tighter axes, larger labels and equation at screen y=-2.65. Palette approximates author-supplied Modern Physics Galilean screenshot. Existing white Matplotlib assets and all book media/notebook cells unchanged. Previous rendered scene source archived separately for provenance. New scene and helper are authoring candidates, not rendered or accepted; preview must verify clipping, label collisions, equation/control clearance, head visibility and timing. Next .08.06 author render review and integration; .08.07 Figure 2.4 migration; native 3D alias gate remains open. No deployment or handoff.


### 1.1.09.08.05.01 — Source-derived Manim style

Author-supplied STR_manim.ipynb preserved verbatim under Design/References/Manim. ReferenceFrames establishes #101820, GREY_B, BLUE_B, ORANGE, YELLOW; LightConeDisplacement supplies GREEN_C and Arrow3D proportions thickness .025, height .18, radius .064. Use native constants lazily and scale these proportions by 1.25 (basis), 1.75 (components), 2 (resultant) for readability. Retain smooth shaft/cone growth rather than donor FadeIn. Fixed-frame pre-typeset equation reveals color-matched terms as components complete, then magnitude after resultant; 44 pt, y=-2.65. White Matplotlib figures/GIFs and all published media and instructional cells unchanged. This supersedes approximate palette guidance for vector Manim scenes only; donor also contains other scene-specific backgrounds. Author preview must verify framing, cone visibility, equation clearance and labels; no local Manim render. Next .08.06 author-render review. Native figure alias gate remains open.


### v1.1.09.08.05.02 — Authoring refinement

Add a neutral gray short-dash dotted horizontal projection from (0,0,0) to (4,3,0) after resultant completion. Orbit camera azimuth from -48 to -20 degrees over 3 seconds, preserving elevation 68 degrees, zoom 1 and fixed-frame equation; hold final view 5 seconds. Proposed angle requires author preview for separation, clipping and labels. No Manim render available locally. Existing published media and Matplotlib assets untouched.


### v1.1.09.08.05.03 — Orbit zoom clearance

During the final three-second orbit, interpolate camera zoom from 1.00 to 0.85 while retaining elevation 68 degrees, azimuth -48 to -20 degrees, fixed-frame equation and five-second hold. Author reported z-axis clipping. Preview entire orbit; clearance not verified locally. Python syntax, notebook schema and embedded scene consistency checked. Full regression suite not rerun; no instructional or published media changes.


### v1.1.09.08.06 — Author-rendered Cartesian animation integration

Replace existing Figure 2.14 MP4 and poster with byte-identical author assets from Cartesian3D_manim-assets(2).zip. Scene source matches v1.1.09.08.05.03 exactly; shared helper not supplied in export, retained from repository. H.264 1920×1080, 60 fps, 25.95 s. Two-second sampled frames and poster reviewed: dotted xy projection, final orbit separation and axis clearance satisfactory; initial resultant briefly overlaps y-axis as expected. Browser playback controls, continuous frame clearance and hosted build remain unverified. Existing figure labels, static tab, instructional cells and white Matplotlib assets unchanged. Next .07 Figure 2.4 Manim migration. No deployment or consolidation.


### Current Manim standard (v1.1.09.08.08)
The source-derived donor palette (#101820, native Manim constants) supersedes earlier approximate colors and open-tip Manim guidance. Use shared smooth planar filled tips and 3D cones, exact endpoints, readable fixed-orientation labels and fixed-frame equations above controls. Match component colors in equations where pedagogically useful; the accepted Figure 2.4 render retains white intermediate equations. Keep Matplotlib static figures and GIFs white. The accepted Cartesian scene includes dotted xy projection and a final orbit with zoom 1.00 to 0.85. Both author renders are integrated; hosted acceptance is pending. Retain separate 3D figures until native alias compatibility is proven.
