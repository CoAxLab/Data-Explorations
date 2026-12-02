# Mediation and moderation

## The question and the claim

An interaction describes how a conditional association varies. Causal moderation and mediation require additional design and identification assumptions. A disappearing direct-effect p-value is neither necessary nor sufficient to establish causal mediation.

## What you should be able to do

- Specify the scientific target and the observations needed to address it.
- Draw the causal graph, list assumptions, and compare estimates under a confounded and unconfounded simulator. Plot continuous interactions without median splitting.
- Explain the assumptions, uncertainty, and limits of your conclusion.

## Worked investigation

Generate a system with a known indirect effect, then add an unmeasured common cause of mediator and outcome. Compare fitted products with the known intervention effect. The [worked notebook](../notebooks/mediation-and-moderation.ipynb) is self-contained and uses documented teaching data. Its output is evidence about that example, not a finding about a human population.

## Challenge the result

Observed associations can mimic mediation. Correlation between predictors is not itself a violation of linear regression; causal identification is a different problem. Before running an analysis, predict what this failure would change. After running it, distinguish a software check from a scientific justification.

## Practice and verification

Complete the [exercise](../exercises/mediation-and-moderation.ipynb), then discuss the [interpretation questions](../discussions/mediation-and-moderation.md). Submit a runnable notebook, your assumptions, and a short evidence-based interpretation. The [shared analysis workflow](../guides/analysis-workflow.md) defines the reporting and assessment standard.

For AI assistance, first write your own target and expected behavior. Use generated suggestions as candidates, inspect the code or claims, and retain evidence of the checks you performed. The [AI analysis guide](../guides/ai-assisted-analysis.md) includes a saved-output activity that requires no account or paid service.

## Connection across lessons

Apply the earlier distinction between prediction and explanation; power simulations must reproduce the actual planned analysis.

## Earlier lecture resources

The recordings and slides below are retained from the earlier course edition and have not been revised. Use the written chapter, revised notebook, and exercise for current definitions and procedures; earlier examples may conflict with the corrections described here.

## Required readings

[Preacher, K. J., & Hayes, A. F. (2008). Asymptotic and resampling strategies for assessing and comparing indirect effects in multiple mediator models. Behavior research methods, 40(3), 879-891.](https://link.springer.com/article/10.3758/BRM.40.3.879)

## Lecture (Video)

[![Mediation and moderation](../thumbnails/mediation-and-moderation.jpeg)](https://youtu.be/4tBi1BArYd8 "Mediation and moderation")

## Slides (PDF)

[![Mediation and moderation](../thumbnails/mediation-and-moderation.jpeg)](https://github.com/CoAxLab/Data-Explorations/blob/main/book/slides/mediation-and-moderation.pdf "Mediation and moderation")
