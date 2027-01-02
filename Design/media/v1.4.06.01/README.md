# M01c label correction — v1.4.06.01

The layered animation generator is unavailable. This is a reproducible raster-level correction of the exact accepted v1.4.06 donor. The original is retained without modification (Git blob 4ed8a64b112334f8c8e41e92e5b8207019297dd4, SHA-256 f11ccb79eb5ea159a53203b354f99baf7a6916ca5c751461369feb316e959b54). The lettering was partially occluded so it was recreated, not extracted; old label pixels were restored using static background and a same-shaft sample. The source is a frame correction, not the absent layered animation generator.

Run from the repository root with Python, NumPy 2.3.5, Pillow 13.0.0 and DejaVuSans-Oblique.ttf (SHA-256 e2f09289f4276309a36b9a93e5a0ac64957ef3eb7158151b243d41f667151ee4 at /usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf):

```sh
python Design/media/v1.4.06.01/correct_m01_label.py Design/media/v1.4.06.01/original/skater_force_motion.gif /tmp/m01-corrected.gif
python Design/media/v1.4.06.01/verify_m01_label.py Design/media/v1.4.06.01/original/skater_force_motion.gif /tmp/m01-corrected.gif
```

The corrected publication file is Chapter05/skater_force_motion.gif (Git blob e640f055ba08b1d6fc854eb45c43e91b5649832b; SHA-256 57d67f9bff04d06de66f4320998c21dc653767ee604173a174527ed00122abb5). Do not overwrite it during normal builds.

Verification: all 45 frames, individual durations, 1100x620 dimensions, infinite loop, 11 original opening frames, 15,269 changed pixels confined to old/new label patches, min measured label/shaft clearance 9.63 px. Selected fade-in and moving frames visually inspected locally; author and hosted acceptance remain pending. All other pixels remain exact after GIF re-encoding.
