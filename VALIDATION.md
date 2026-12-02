# Revision validation — 2026-10-28

## Results

- All 119 active TOC sources passed schema, R-kernel, duplicate-reference, and local source-link checks.
- All 34 worked and foundations notebooks executed successfully in fresh R kernels with errors disallowed. Outputs are saved in the internal working copy, not in the source notebooks. Subsequent unchanged runs reuse digest-validated execution results.
- The 27 student exercise notebooks are intentionally incomplete assignments and were copied without executing student answer cells. After replacing the shared template with distinct assignments, all 27 supplied starter setups were independently run successfully using Rscript in their exercise working directory. This verifies the supplied data/setup code, not completed student solutions.
- The final complete HTML build passed with warnings treated as errors (Jupyter Book `--all --warningiserror --keep-going`).
- All 122 rendered HTML pages passed local navigation, image, stylesheet, script, and download target existence checks. This does not check external services or fragment anchors.
- The PCA figure was visually inspected. R on this Mac exports transparent PNG backgrounds; the book supplies a white background for notebook output images to maintain legibility in dark mode.
- `git diff --check` passed. Slide files have no staged or unstaged changes.

## Reproduction

Tested with Python 3.11.8, Jupyter Book 1.0.4.post1, nbclient 0.10.2, and R 4.2.1. The current project build environment is `.venv`. Follow the README to recreate it.

```sh
make build
```

The canonical entry point is `book/_build/html/index.html`. Notebook results and recorded R packages are in `build/work/execution-manifest.json` and `build/work/R-environment.txt`.

The Python lock captures the resolved build environment. The R lock captures installed package versions and their dependency closure; a clean-machine `renv::restore()` was not tested. R, operating-system libraries, and interactive notebook front ends require separate provisioning.

## Review boundaries

Execution and build checks do not establish pedagogical effectiveness. Instructor review should consider course pacing, prerequisite knowledge, and exercise difficulty.

Slides, videos, historical source notebooks, and the backup TOC were not revised. The generated site is replaced by the canonical build. Earlier-edition resource labels explain potential differences from the written curriculum. Existing staged changes were not reset or restaged.

AI annotation outputs are explicitly fabricated teaching fixtures. Live AI services and pretrained-feature extensions were not executed. The HCP companion is descriptive and explicitly limits inference because family/site metadata are absent from the bundled extract. No participant records were uploaded to external AI services.

No publication or Git commit was performed.

## Project-local build environment — 2026-12-02

Reproduced the reported missing-NumPy dependency warnings in the default Miniconda Python. Created a fresh project `.venv` with Python 3.11.8 and installed `requirements-build.lock.txt`; `.venv/bin/python -m pip check` reported no broken requirements. The Makefile now defaults to this interpreter instead of the shell's `python`.

`make build` completed successfully using the project environment, reusing unchanged verified notebook executions, passing the strict HTML build and local target checks across 122 HTML pages. The shared Miniconda environment was not repaired or modified. The README documents the explicit setup commands and how to distinguish this separate environment problem from the book build.

## Canonical publishing output — 2026-12-02

`make build` now writes the validated site to `book/_build/html`. Internal notebook execution files were migrated to `build/work`; `build/review` and its competing HTML output were removed. Previous generated outputs were preserved in `build/archive/pre-canonical-build-20261202-123123.zip` before replacement.

The canonical build passed the warning-as-error render and local target checks across 122 HTML pages. All 61 downloadable notebooks match the authored notebook cells; the revised visualization exercise is present and the historical cross-validation page is absent. A fresh render replaces the whole generated output only after validation, preventing obsolete pages from surviving subsequent builds. Generated HTML is visible to Git; internal build files remain ignored. Existing staged changes were not reset or restaged, and no commit or push was performed.
