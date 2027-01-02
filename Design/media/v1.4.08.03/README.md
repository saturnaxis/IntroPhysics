# IntroPhysics v1.4.08.03 — Common-force figure bundle

Author-approved local proposals: F08-B through F08-E version 2; F08-F version 4 (30-degree label position only). F08-A normal-force sign and F08-C tension clarification separately approved. Unannotated original generated artwork is retained under artwork/. All force vectors, labels, axes, component construction guides, angle annotations and the spring geometry are rendered with Matplotlib. Retain the original incline asset and all previously accepted figures; no changes to worked examples or computational outputs. Figure anchors and numbering remain unchanged.

From the repository root, with the versions in manifest.json:

    python Design/media/v1.4.08.03/render_figures.py --output /tmp/f08-rendered
    python Design/media/v1.4.08.03/verify_bundle.py --rendered /tmp/f08-rendered

Exact local byte comparison passed for all five publication images. The renderer contains assertions for the incline projection geometry, symmetric tightrope sag and sled force projections and balance. Hosted technical acceptance remains pending; preserve full scientific and browser validation gates, including comprehensive and direct Colab acceptance before promotion.
