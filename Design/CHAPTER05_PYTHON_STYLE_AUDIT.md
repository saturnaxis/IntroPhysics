# Chapter 5 Python style audit

**v1.4.04.04.08.05.01** · Reviewed [the accepted notebook](https://github.com/saturnaxis/IntroPhysics/blob/871c2829b4a25864fec21409942456adc202f9e9/Chapter05/newtons-laws.ipynb) against the [Python style guide](PYTHON_STYLE_GUIDE.md), [worked-example guide](WORKED_EXAMPLE_STYLE_GUIDE.md) and [development map](CHAPTER05_DEVELOPMENT_MAP.md). Cell indices start at zero. Line numbers start at one and include any leading blank line. The shared helper in cell 5 is outside the eleven examples.

## Findings for author review

All eight plotting cells create figures and axes explicitly and restore the previous font size. Seven call the canonical draw_fbd helper. The lawnmower shows a known resultant with no invented applied forces. The three numerical cells need no plotting setup. All eleven keep function calls on one physical line and avoid semicolon chains, context managers and plt.subplots. The two split list assignments in cart Part 1 and one in the stone example merit attention. Several long single lines can be shortened by naming related data.

| Cell | Example | Recommendation for .08.05.02 |
|---|---|---|
| 9 | Applying Newton's 1st Law to your car | Retain both panels, shared limits and printed vector sums. The font and axes follow the guide. |
| 13 | Pushing a Lawnmower | Remove the unused NumPy import on line 1. Keep the independent reconstruction of the net force and both annotations. |
| 15 | Comparing Forces | Retain. Both panels reuse the same labels and limits, so the change in horizontal balance is visible. |
| 17 | Thrust on a Sled | Lines 22–24 and 30 repeat the thrust vector and label offsets. Name the four schematic vectors and reuse the thrust entry four times in the ordered list. Name the label offsets separately. Preserve the seven arrows, visible friction, tip-to-tail thrusts, equation and separate physical calculation. |
| 20 | Force on a Soccer Ball | Line 29 combines vectors, labels, limits and offsets in 240 characters. Give the three parallel lists names and keep the call on one line. Preserve the existing resultant and component interpretation, axis settings and label order. |
| 22 | Mass of a Car | Retain the signed component ratio and unit-bearing output. No imports are needed. |
| 24 | Several Forces | Retain the four explicit vectors, signed sum and division by mass before output formatting. Keep the guard digits. |
| 31 | Lifting a Stone | Lines 20–22 can use a compact two-entry list with named vectors. Lines 34–35 mix an f-string with percent formatting and use a backslash-space escape. Use raw formatted strings with identical math text and rounding. Preserve the dashed reference line. |
| 36 | Forces on a Stationary Object | Retain the agent-specific names, representative units and zero vector. The printed explanation identifies the equilibrium check. |
| 38 | Force on the Cart (Part 1) | Compact lines 26–37 into parallel force and label assignments ordered floor, friction, normal, weight. Keep each assignment on one line and preserve all four signs and offsets. |
| 40 | Force on the Cart (Part 2) | Match Part 1 spacing on lines 25–26. On line 8 reuse the named cart and equipment masses and friction after defining them. Keep the cell independently executable with the full System 1 mass in the acceleration calculation. Preserve the primed labels and professor's force. |

## Boundaries and acceptance

Cells 9, 13 and 15 use the 20-point default. Cells 17, 20, 31, 38 and 40 set smaller fonts immediately before constructing their accepted canvases. Their annotation placement also depends on the last text artist. Keep the existing settings and artist order. Applying a blanket font or canvas change would alter the accepted diagrams. Any graphical revision requires separate figure-specific approval.

For approved edits, compare each cell with this baseline using the same environment and the helper where required. Check unrounded quantities before comparing formatted streams. Verify identical image dimensions, pixels, labels, limits, directions and offsets. Preserve all unaffected cells, assignments and review regions. Repeat the checks for subsequent example batches and the Unit 1 audit. Record direct Colab execution separately. Hosted preview checks cannot establish that acceptance.
