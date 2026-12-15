# Getting started

## Learning environment

Use the course's tested R environment rather than installing packages inside a notebook. RStudio is useful for developing functions; Jupyter with the R kernel presents narrative, computation, and output together. Open notebooks from their containing directory and run them top to bottom after restarting the kernel.

From the repository root, follow the README's environment setup. `scripts/setup_r.R` installs missing dependencies explicitly; `renv.lock` records tested R package versions. Python build dependencies are recorded in `requirements-build.lock.txt`. A lock records software; it does not certify an analysis or reproduce a changing remote service.

To work interactively, use a Jupyter front end installed in the same environment and select the **R** kernel. Do not assume a generic hosted Python notebook automatically supports R. Local fresh-kernel execution is the reference workflow.

## First successful run

1. Open the Quantitative epistemology investigation.
2. Restart the R kernel and run all cells in order.
3. Check that the data contain unique trial identifiers and finite reaction times.
4. Read the final `sessionInfo()` output and record the code revision.
5. Change one prespecified simulation condition and explain what changed.

The notebooks include a collapsible setup cell containing the shared simulation, splits, metrics, and scaling functions maintained in `book/R/course.R`. Run that cell first; no separate helper file is needed when opening a notebook in Colab. A row in the lexical simulation is a participant–item trial. `rt` is in milliseconds, `correct` is binary, and `frequency` is an artificial log-frequency-like scale. These synthetic values are not human-subject results.

## Optional foundations

- [R functions and coding habits](../foundations/r-functions.ipynb): vectors, functions, documentation, and notebook discipline.
- [Matrix refresher](../foundations/matrix-refresher.ipynb): dimensions, transposes, rank, and regression notation.
- [Calculus refresher](../foundations/calculus-refresher.ipynb): derivatives, logarithms, and expectations.

These references support the investigations. You need not memorize every command: you should be able to explain it and check its result.

## Version control and reproduction

Create a repository using your institution's current access requirements. Separate raw and derived data, exclude credentials and restricted participant records, and commit code, schemas, environment specifications, and documentation. Inspect diffs before accepting changes. Use the current instructor-provided submission destination.

For Git authentication, follow the current [GitHub authentication documentation](https://docs.github.com/en/authentication), rather than embedding a token in a notebook. Use restricted or synthetic examples when needed, and share only material you have permission to share.

## Reading references

Use the [second edition of R for Data Science](https://r4ds.hadley.nz/) for current tidyverse practice and the [official ISL site](https://www.statlearning.com/) for the R second edition and optional Python companion. The [renv documentation](https://pkgs.rstudio.com/renv/articles/renv.html) explains recording and restoring R dependencies.

## Opening a notebook in Google Colab

Use the Google Colab option in the launch menu above a notebook page. Use an R runtime and run all cells from the top, including the collapsed shared-helper cell. The helper functions are included inside each notebook that needs them; there is no repository-relative `source()` call to resolve.

The launch button does not install optional R packages. Follow each lesson's package prerequisites. The lexical and HCP real-data companions also require the documented data files and directory layout; opening a notebook does not transfer those data or grant permission to upload restricted data. Use the synthetic investigations when those files are unavailable.
