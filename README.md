# Data Explorations

An R-based Jupyter Book on scientific data analysis in psychology and neuroscience.

The active curriculum is `book/_toc.yml`. Earlier slide PDFs and videos are retained unchanged; the written chapters and practical material are the revised teaching reference. Files outside the active TOC, including `.old` notebooks and TOC backups, are historical and are not built or executed.

## Build and verify

Use Python 3.11 and R 4.2 or newer. Create a virtual environment, then install the fully resolved Python environment:

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements-build.lock.txt
Rscript scripts/setup_r.R
make build PYTHON=.venv/bin/python
```

`setup_r.R` installs declared R packages into the active R library if missing and registers IRkernel in the project virtual environment. Set `JUPYTER_PREFIX` to another virtual-environment path if needed. Setup does not run during a lesson or build. The root `renv.lock` records versions used for verification; install renv and call `renv::restore()` to reproduce those R package versions. R itself and system libraries must be provisioned separately. See `VALIDATION.md` for the tested environment and results.

`make check` validates the active TOC, notebook schemas, and local source links. `make execute` creates an isolated source copy under `build/review/book`, executes worked notebooks and foundations in fresh R kernels, and writes outputs only to that copy. Exercises remain unexecuted templates. `make build` renders that executed copy, with warnings treated as errors. The original `book/_build` directory and staged Git changes are not overwritten; nothing is published automatically.

Read the result at `build/review/book/_build/html/index.html`. Use a new `BUILD_DIR` to keep multiple review builds. The execution manifest includes outcomes for every notebook, which also records `sessionInfo()`. Source notebook outputs are intentionally empty so stale output cannot masquerade as a verified result.

## Teaching structure

- 27 chapters, each with a question-led investigation, discussion, and independent exercise.
- Optional R/functions, matrix, and calculus foundations.
- Shared reporting and assessment rubric.
- Offline annotation-audit and modern-model-comparison labs.
- Synthetic recurring lexical-decision data, with optional bundled lexical/HCP data extensions.

The revision and scope are documented in `REVISION_NOTES.md`. Data in `book/exercises/lexDat` and `book/exercises/hcp_data` are retained; consult their original provenance and access conditions before redistribution or external AI use.
