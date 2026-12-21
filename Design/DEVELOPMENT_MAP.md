# IntroPhysics | Revision protocol

Keep Chapter 1 in its current single notebook and preserve its URL. Use Sol 6.2 Instant for one bounded change per pass. Ask Billy for permission before any agentic handoff. Record checks and outstanding issues with each version.

## Publication

For each push to main, validate the book and deploy Pages directly from `_build/html` using the Pages artifact workflow. Never commit generated docs or build output. Every changelog entry must include a version, descriptive heading and short summary. Minor versions receive only a changed-files ZIP for upload, with paths relative to the repository root. Record deletions separately. Only accepted chapter milestones v1.X.00 receive official GitHub Releases, tags and a full-source package. X counts completed chapters. Check the exact deployed commit before tagging. Retry safely without duplicate tags or releases.

## Work queue

Each number below is the YY component of v1.0.YY.

01 Published audit and policy baseline.
02 Introduce Pages artifact deployment and milestone automation. Existing workflows were omitted from the supplied archive; author must retire conflicting workflows and verify the first hosted run.
03 Add build and link checks. Baseline source candidates; retain hosted build logs for subsequent warning comparison. Author confirmed v1.0.02 deployment.
04 Source implementation complete: disable narration across Chapter01 through Chapter14. Hosted verification pending. Inventory each notebook, shared player scripts and notices. Preserve other audio and videos. Leave narration file deletion to Billy. Build without narration assets and verify zero player requests on all fourteen pages.
05 Source implementation complete: Chapter 1 copy pass; see CHAPTER01_COPY_PASS.md. Hosted verification pending.
06 Source implementation complete: scale calculations and associated checkpoints corrected; hosted verification pending.
07 Verify standards and uncertainty.
08 Check worked examples, Python and cross-references.
09 Establish figure conventions and review M51.
10–12 Replace figures 1.2, 1.3 and 1.4 individually.
13 Add ruler and rounding diagrams if they clarify the text.
14 Verify captions, accessible labels and layout.
15–16 Implement Watch styling, then migrate the four videos.
17 Remove PhET and check oPhysics fit, embedding and direct links.
18 Establish responsive Explore embeds and static-first tabs.
19–26 Deliver one activity per pass in order of magnitude, model selection, prefixes, conversion, dimensions, precision, ruler reading and significant digits.
27 Check desktop, tablet, phone, keyboard, dark and light themes.
28 Recheck scientific accuracy, links and accessibility.
29 Review outstanding issues and record rendered acceptance.

After Chapter 1 acceptance, publish v1.1.00. Begin Chapter 2 at v1.1.01.

## Media conventions

Follow the [Calculus Guide](https://github.com/saturnaxis/CalculusGuide/blob/main/Design/DESIGN_PRINCIPLES.md) and [SPOCK tutorial](https://saturnaxis.github.io/spock-tutorial/home.html). Keep essential arguments in prose. Pair only equivalent representations in tabs. Preserve the numbered static figure first. Test iframe sizing after tab activation. Provide labeled keyboard controls, responsive layout, reset and a short exploration prompt. Link the creator in each Watch heading and include a direct video link.
