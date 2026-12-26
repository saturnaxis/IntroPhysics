
## v1.1.11.06.05.07 — Performance and scrolling

Eight Chromium batches at 768 CSS px, both themes, actual inlined assets. Real mouse down/up with synthetic pointer moves at 17 ms intervals (120 moves); not a physical device benchmark. Callback durations exclude paint; missed frames estimated from median rAF interval, not compositor telemetry. Mutation counts include text node replacements. All eight outside-graph CDP touch swipes scrolled a padded fixture. Focus outline/background contrast calculated from observed colors: light 6.84:1, dark 9.60:1; not exhaustive focus adjacency. Eleven notebook/media members in consolidated v1.1.10 archive byte-identical. Full repository baseline not established. No implementation changes.

| Activity | Theme | Frames | Estimated missed | Mean callback ms | Max ms | Added/removed nodes | Scroll px |
|---|---|---:|---:|---:|---:|---:|---:|
| distance-displacement | light | 128 | 0 | 0.27 | 3.10 | 56/56 | 449 |
| distance-displacement | dark | 129 | 2 | 0.51 | 32.40 | 56/56 | 335 |
| vector-addition | light | 130 | 0 | 0.89 | 4.50 | 360/360 | 471 |
| vector-addition | dark | 130 | 0 | 0.86 | 5.80 | 357/357 | 448 |
| vector-components | light | 131 | 0 | 0.67 | 1.40 | 480/480 | 335 |
| vector-components | dark | 130 | 0 | 0.77 | 4.40 | 480/480 | 458 |
| vector-products | light | 129 | 0 | 0.75 | 4.70 | 90/66 | 475 |
| vector-products | dark | 128 | 0 | 0.68 | 6.90 | 90/66 | 472 |

Outstanding: exhaustive numerical precision across activities, extreme annotation clearance, mathematical typography, graphical intersection contrast against actual adjacent pixels, full repository continuity and same-origin iframe bridge. One dark distance callback exceeded a nominal 16.7 ms frame budget; repeat on physical hardware before diagnosing a defect. Node counts do not establish SVG element reconstruction because text nodes are included. Prior evidence retained. Standalone acceptance remains conditional. VERSION 1.1.10.
