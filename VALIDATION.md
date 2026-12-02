# Revision validation — 2026-10-28

## Results

- All 119 active TOC sources passed schema, R-kernel, duplicate-reference, and local source-link checks.
- All 34 worked and foundations notebooks executed successfully in fresh R kernels with errors disallowed. Outputs are saved in the review copy, not in the source notebooks. Subsequent unchanged runs reuse digest-validated execution results.
- The 27 student exercise notebooks are intentionally incomplete assignments and were copied without executing student answer cells. After replacing the shared template with distinct assignments, all 27 supplied starter setups were independently run successfully using Rscript in their exercise working directory. This verifies the supplied data/setup code, not completed student solutions.
- The final complete HTML build passed with warnings treated as errors (Jupyter Book `--all --warningiserror --keep-going`).
- All 122 rendered HTML pages passed local navigation, image, stylesheet, script, and download target existence checks. This does not check external services or fragment anchors.
- The PCA figure was visually inspected. R on this Mac exports transparent PNG backgrounds; the book supplies a white background for notebook output images to maintain legibility in dark mode.
- `git diff --check` passed. Slide files have no staged or unstaged changes.

## Reproduction

Tested with Python 3.11.8, Jupyter Book 1.0.4.post1, nbclient 0.10.2, and R 4.2.1. The build environment for this run is `/tmp/data-explorations-build-env`. Follow the README to create a persistent project environment.

```sh
make build PYTHON=/tmp/data-explorations-build-env/bin/python
```

The review entry point is `build/review/book/_build/html/index.html`. Notebook results and recorded R packages are in `build/review/execution-manifest.json` and `build/review/R-environment.txt`.

The Python lock captures the resolved build environment. The R lock captures installed package versions and their dependency closure; a clean-machine `renv::restore()` was not tested. R, operating-system libraries, and interactive notebook front ends require separate provisioning.

## Review boundaries

Execution and build checks do not establish pedagogical effectiveness. Instructor review should consider course pacing, prerequisite knowledge, and exercise difficulty.

Slides, videos, historical notebooks, the backup TOC, and the previously generated site were not revised. Earlier-edition resource labels explain potential differences from the written curriculum. Existing staged changes were not reset or restaged.

AI annotation outputs are explicitly fabricated teaching fixtures. Live AI services and pretrained-feature extensions were not executed. The HCP companion is descriptive and explicitly limits inference because family/site metadata are absent from the bundled extract. No participant records were uploaded to external AI services.

No publication or Git commit was performed.
