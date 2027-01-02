# v1.4.07.03.01 — Author figure corrections

The accepted source art remains in ../v1.4.07.03/artwork/. The original renderer and manifest remain unchanged as historical records at 5952a19ca0d6ccaea1e661cc7ffcf5f9bf5b8ac7. This version's renderer reproduces the complete six-figure bundle; only Figures 5.3, 5.4, 5.5, 5.6, and 5.13 changed. The exact local approved previews and final rerender were byte-identical for all six assets; Figure 5.7 was byte-identical to the parent. Preserve the five correction boundaries and the original artwork. See manifest.json for all six current outputs, source and retained art. Run:

```sh
python Design/media/v1.4.07.03.01/render_figures.py --output /tmp/f07-corrected
python Design/media/v1.4.07.03.01/verify_bundle.py --rendered /tmp/f07-corrected
```

Runtime matches v1.4.07.03. Hosted browser and publication acceptance still required. The former manifest must be evaluated against its historical commit, not the revised working tree.
