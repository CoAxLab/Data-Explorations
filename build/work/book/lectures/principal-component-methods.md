# Principal component methods

## The question and the claim

PCA compresses variation in predictors. The directions with the most predictor variance need not predict the outcome or correspond to meaningful constructs. PCR chooses predictive complexity after unsupervised projection; PLS learns directions using the outcome.

## What you should be able to do

- Specify the scientific target and the observations needed to address it.
- Compare components needed for predictor reconstruction and outcome prediction; justify the difference. Distinguish measured brain volumes from psychological constructs.
- Explain the assumptions, uncertainty, and limits of your conclusion.

## Worked investigation

Calculate explained variance correctly, then construct a low-variance direction carrying the predictive signal. Tune PCR components within training-side folds. The [worked notebook](../notebooks/principal-component-methods.ipynb) is self-contained and uses documented teaching data. Its output is evidence about that example, not a finding about a human population.

## Challenge the result

A convincing two-dimensional cluster plot does not establish categories. Choosing components from all data before validation leaks information about the assessment sample. Before running an analysis, predict what this failure would change. After running it, distinguish a software check from a scientific justification.

## Practice and verification

Complete the [exercise](../exercises/principal-component-methods.ipynb), then discuss the [interpretation questions](../discussions/principal-component-methods.md). Submit a runnable notebook, your assumptions, and a short evidence-based interpretation. The [shared analysis workflow](../guides/analysis-workflow.md) defines the reporting and assessment standard.

For AI assistance, first write your own target and expected behavior. Use generated suggestions as candidates, inspect the code or claims, and retain evidence of the checks you performed. The [AI analysis guide](../guides/ai-assisted-analysis.md) includes a saved-output activity that requires no account or paid service.

## Connection across lessons

Compare compression with shrinkage and return to uncertainty in the Understanding part.

## Earlier lecture resources

The recordings and slides below are retained from the earlier course edition and have not been revised. Use the written chapter, revised notebook, and exercise for current definitions and procedures; earlier examples may conflict with the corrections described here.

## Required readings

[Chapter 6: Linear model selection and regularization. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). An Introduction to Statistical Learning: with Applications in R (2nd edition). New York: Springer](https://link.springer.com/book/10.1007/978-1-0716-1418-1)

## Lecture (Video)

[![Principal component methods](../thumbnails/principal-component-methods.jpeg)](https://www.youtube.com/watch?v=Watmz5hdnyM "Principal component methods")

## Slides (PDF)

[![Principal component methods](../thumbnails/principal-component-methods.jpeg)](https://github.com/CoAxLab/Data-Explorations/blob/main/book/slides/principal-component-methods.pdf "Principal component methods")
