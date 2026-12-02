# Written curriculum revision — 2026-10-28

## Scope

Revised all 27 active chapters, worked investigations, discussions, and exercises. Added three guides, three foundations references, two AI/modern-method labs, and two real-data companions. The active TOC now contains 119 source pages, including 34 executable worked/foundations notebooks and 27 student exercise templates.

Slides and videos were deliberately left unchanged. Each chapter labels these as earlier-edition resources, since they can conflict with corrected written definitions. Historical notebooks and the backup TOC remain outside the active curriculum. Existing staged build artifacts, the staged cross-validation notebook, and local data files were not reset or staged by this revision; edits are in the working tree.

## Pedagogy and implementation

The main labs were substantially rewritten as focused investigations rather than patched function tours. They use known simulations to make assumptions and failure cases inspectable. The original functions, matrix, and calculus teaching is retained in corrected foundations notebooks. Real-data companions use the bundled lexical and HCP extracts with explicit exclusion, sampling, and interpretation limits. Existing CSVs were not changed.

| Chapters | Main change |
|---|---|
| Quantitative epistemology; openness | Separate descriptive, predictive, and causal claims; verify reproduction and unit changes |
| Theory; testable hypotheses | Discriminating predictions, explicit simulators, parameter-recovery checks |
| Architecture; cleaning | Observational units, key/cardinality checks, exclusion ledgers and sensitivity |
| Both visualization chapters | Raw/grouped views, reader tasks, accessible comparisons, uncertainty interpretation |
| Statistical learning | Repeated-sample bias/variance simulation instead of an asserted universal U curve |
| Linear models; OLS; limitations | Coefficient units, stable QR solution, rank, diagnostics, distinctions between optimization and inference |
| Classification | Probability metrics, majority baseline, calibration, threshold and population targets |
| Mixed effects | ML-compatible comparisons, crossed effects, convergence/singularity and new-group prediction |
| kNN; cross-validation | Fold-wise preprocessing, explicit group splits and honest tuning/evaluation |
| Resampling | Sampling unit, bootstrap intervals, exchangeability and finite-permutation correction |
| Mediation/moderation | Known versus confounded mechanisms, continuous interactions, identification limits |
| Power | Power versus interval coverage, null checks, Monte Carlo SE and participant/trial design |
| Model selection; regularization | Retain all outcomes, repeated selection, disjoint indices, inner tuning, shrinkage versus sparsity |
| Principal components | Squared-standard-deviation variance fractions, low-variance signal, fold-wise projection, PCR/PLS |
| p-values; Bayes factors | Null/tail-probability definitions, multiplicity, analytic marginal likelihood and prior sensitivity |
| Errors; storytelling; social theories | Failure audits, claim ledgers, shared evidence and capstone peer reproduction |

Exercises were subsequently rebuilt as 27 distinct assignments after review exposed excessive template reuse. Each now supplies concrete starter data, topic-specific stages, and a tailored submission checklist. Activities include a guarded database join, a visual redesign/readability audit, a threshold-cost decision, paired resampling, a budget-constrained power study, and a joint replication protocol. Shared submission rules appear once in the workflow guide; AI critique is required only when it serves the lesson. Calendar dates and personal submission contacts have been removed from the active curriculum. The rubric rewards design, implementation, verification, and interpretation; unexpected results are acceptable.

## AI and modern analysis

The shared guide distinguishes AI as an authoring assistant, as a measurement/feature step, and as a prediction system. Offline annotation outputs are explicitly fabricated teaching fixtures, never presented as empirical performance of a real model. The model-comparison lab implements bagged regression trees with a linear and mean baseline and a shifted-population challenge.

Frozen pretrained-feature and live-model extensions are specified but optional: no model download, service subscription, or external upload is required by the core curriculum. They are not claimed as executed empirical AI evaluations. Real participant data remain local.

## Reproducibility

The build executes notebooks in an internal working copy under `build/work` and writes the validated public site to `book/_build/html`. This replaces the earlier separate review-output layout. Worked notebooks execute in fresh R kernels; incomplete student exercises are intentionally not executed. Local link/schema checks and a strict warning-as-error HTML build detect structural regressions. Python dependencies are fully resolved in `requirements-build.lock.txt`; `renv.lock` records the installed R package environment and its dependency closure. Recording a lock is distinct from testing a clean restore, and system requirements remain external.

See `VALIDATION.md` for actual execution/build results and remaining review boundaries. No publication or Git commit was performed.
