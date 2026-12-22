# Chapter 1 layout and accessibility audit — v1.0.29

Baseline 1.0.28.04. No notebook, artwork, calculation or deployment gate changes.

## Source review

- Five figures: four native tabbed figure wrappers retain labels and captions; eleven manifest SVGs parse as XML. Figure 1.1 external image remains unverified. Explicit SVG publication and byte-level gate retained; actual Sphinx build unavailable.
- Eight activities: eight direct-link declarations and iframe titles; static-first integration retained. Filled diamond and scoped Watch icon rules present. Shared CSS limits standalone width to 960 px (800 px for comparison layouts), control width to 280 px, stacks at 600 px, and reserves focus padding.
- Four Watch admonitions: responsive aspect-ratio and theme rules present; actual video playback and captions not tested. Seven checkpoints and four exercise directives retained; rendered disclosure, equations and keyboard traversal pending.
- Calculated contrast: activity text 14.57:1 light, 13.90:1 dark; activity focus accent 7.32:1 light, 9.60:1 dark; Explore accent against body 6.40:1 light, 9.21:1 dark. These are selected palette pairs, not a full WCAG audit.

## Browser fixture

Run `python tools/audit_chapter01_layout.py` from repository root with Playwright and Chromium installed. 128/128 combinations passed (eight activities, four widths 320/600/800/1920, two themes, standalone and srcdoc parent fixture). Checked horizontal document containment, maximum main width, programmatic focus outline presence and horizontal clearance, keyboard Reset activation; no page errors on final run. Fixtures use inline local assets and fixed-height frames, not generated book HTML. No claim of complete tab-order, touch, visual typography, or actual iframe height synchronization verification.

Initial opaque-origin fixtures exposed invalid postMessage target origin errors. Both bridge scripts now decline opaque origins, preserving strict same-origin checks without wildcard messaging. Fresh document per fixture prevents duplicate global declarations. Local HTTP navigation returned ERR_BLOCKED_BY_ADMINISTRATOR; Sphinx/JupyterBook not installed. Actual hosted navigation, image rendering, captions, tab activation, iframe resizing, theme propagation, checkpoint disclosure, exercise layout and full contrast/keyboard audit remain open. No agentic handoff.
