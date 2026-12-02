# Resampling methods

## The question and the claim

A bootstrap approximates sampling variation; a permutation procedure constructs a reference distribution under a specified null and exchangeability assumptions. Resampling with or without replacement alone does not determine a scientifically valid test.

## What you should be able to do

- Specify the scientific target and the observations needed to address it.
- Name the resampling unit, statistic, null, and exchangeability restriction. Distinguish uncertainty in apparent accuracy from uncertainty in held-out performance.
- Explain the assumptions, uncertainty, and limits of your conclusion.

## Worked investigation

Bootstrap participant-level mean reaction time, construct an interval, and use a two-sided permutation test on independent simulated groups with known null structure. The [worked notebook](../notebooks/resampling-methods.ipynb) is self-contained and uses documented teaching data. Its output is evidence about that example, not a finding about a human population.

## Challenge the result

Resampling trials as if they were independent ignores participant clustering. Arbitrarily permuting one correlated predictor need not implement a valid conditional null. Before running an analysis, predict what this failure would change. After running it, distinguish a software check from a scientific justification.

## Practice and verification

Complete the [exercise](../exercises/resampling-methods.ipynb), then discuss the [interpretation questions](../discussions/resampling-methods.md). Submit a runnable notebook, your assumptions, and a short evidence-based interpretation. The [shared analysis workflow](../guides/analysis-workflow.md) defines the reporting and assessment standard.

For AI assistance, first write your own target and expected behavior. Use generated suggestions as candidates, inspect the code or claims, and retain evidence of the checks you performed. The [AI analysis guide](../guides/ai-assisted-analysis.md) includes a saved-output activity that requires no account or paid service.

## Connection across lessons

Keep the validation target fixed and use these uncertainty tools when interpreting indirect associations and study designs.

## Earlier lecture resources

The recordings and slides below are retained from the earlier course edition and have not been revised. Use the written chapter, revised notebook, and exercise for current definitions and procedures; earlier examples may conflict with the corrections described here.

## Required readings

[Chapter 5: Resampling methods. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). An Introduction to Statistical Learning: with Applications in R (2nd edition). New York: Springer](https://link.springer.com/book/10.1007/978-1-0716-1418-1)

## Lecture (Video)

[![Resampling methods](../thumbnails/resampling-methods.jpeg)](https://www.youtube.com/watch?v=aDfEYKdkIGI "Resampling methods")

## Slides (PDF)

[![Resampling methods](../thumbnails/resampling-methods.jpeg)](https://github.com/CoAxLab/Data-Explorations/blob/main/book/slides/resampling-methods.pdf "Resampling methods")
