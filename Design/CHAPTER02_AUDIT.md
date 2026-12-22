# Chapter 2 initial audit — v1.1.01

Author approved the planning scope on 2026-12-22. Baseline: accepted v1.1.00 source archive. This is a documentation-only release, not rendered acceptance.

## Inventory and disposition

`Chapter02/vectors.ipynb`: 67 cells, 19 native code cells, 13 worked examples, eight major sections, 11 checkpoints, eight in-class problems and seven homework problems (two conceptual, five quantitative). The historical figure plan identifies 21 numbered figures and 14 additional visual placements; confirm native numbering during rendering. Preserve all inventories unless a specific change is approved.

| Section | Required review |
|---|---|
| Scalars and Vectors | Scalar versus magnitude, distance versus displacement, equality, subtraction and geometric addition |
| Coordinate Systems and Vector Components | Signed components, quadrant conventions, polar coordinates, right-handed 3D axes |
| Algebra of Vectors | Normalization (zero-vector exception), component operations and equilibrium |
| Products of Vectors | Projection, dot-product sign, cross-product order and torque moment arm |
| In-class Problems | Preserve givens, scope and problem figures |
| Homework | Preserve assignments; link to Section 1.6 and Preamble guide; D2L-only template |
| Reference: Vector Algebra | Retain reusable mathematical reference |
| Reference: Writing Vectors and Equations in LaTeX | Retain vector-specific syntax and Python mapping; link generic primer material |

## Worked examples

Apply the accepted five-stage methodology: visible blockquote, equation-free Model, meaningful Math narrative with symbolic solution before numerical substitution, contextual Conclusion, two-to-three-sentence Verification followed by a native executed Python cell. Explain the purpose of newly introduced functions/packages in one sentence. Reuse code; retain guard digits and round final results. Encourage experimentation separately in a concise margin note. Avoid repetitive prose or calculator drills.

| Example | Review target |
|---|---|
| Ladybug walking on a stick | Signed displacement and chronological plot |
| Geometric Construction of the Resultant | Scale, construction and graphical verification |
| Mouse pointer displacement | Signed components and matching diagram |
| Mouse pointer magnitude and direction | Quadrant reasoning |
| Coins near a well | Missing retained execution output |
| Takeoff of a drone | 3D reasoning and verification |
| Military convoy direction | Angle convention and precision |
| Vector addition component-wise | Duplicate Math/Conclusion headings; recompute from original givens |
| Tug-of-war game with Dug | General equilibrium and robust direction calculation |
| 3D vector magnitude | Fenced code to native cell |
| Military convoy unit vector | Fenced code to native cell; normalization |
| Angle between two forces | Fenced code to native cell; dot-product interpretation |
| Wrench to loosen a nut | Torque direction and precision |

Instructor homework solutions are a pedagogical reference only; do not publish or copy their errors. Check absolute difference of magnitudes, trigonometric signs, centimeter units, array lengths, physical units and signed versus compass directions independently.

## Media and integration

Retain useful artwork and problem geometry. Audit all 21 figures against the reconciled figure plan, including permissions, captions, alt text, mathematical typography and responsive variants. Use consistent arrowheads, equal coordinate scales and direct labels. Reuse canonical assets where appropriate. Migrate 11 checkpoints to the accepted collapsed reasoning format. Review Professor Dave Explains embed and head-to-tail video link for Watch migration; verify titles, credits, captions and playback. Treat the external StickMan GIF as artwork. Four approved interactive targets are listed in the development map; Manim optional. No new media or instructional edits in this release.

## Acceptance gaps

Source inventory is not scientific or rendered acceptance. Re-execute Chapter 2 code during the example passes; independently verify external links, artwork rights and actual generated/hosted layouts. Preserve Chapter 1 and Preamble byte-for-byte during this planning release. Keep strict deployment gates. See CHAPTER02_DEVELOPMENT_MAP.md and VERIFICATION.md.
