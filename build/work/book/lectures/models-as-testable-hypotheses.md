# Models as testable hypotheses

## The question and the claim

A testable model specifies observables, parameters, and conditions under which predictions could fail. A generative statistical model specifies a distribution for data; a mechanistic model makes additional claims about the process. Neither is synonymous with a generative AI system.

## What you should be able to do

- Specify the scientific target and the observations needed to address it.
- Audit a proposed simulator against its equation and verify recovery under both a nonzero effect and a null effect.
- Explain the assumptions, uncertainty, and limits of your conclusion.

## Worked investigation

Simulate reaction times under a known word-frequency effect, fit the stated model, and check parameter recovery over repeated samples. The [worked notebook](../notebooks/models-as-testable-hypotheses.ipynb) is self-contained and uses documented teaching data. Its output is evidence about that example, not a finding about a human population.

## Challenge the result

A simulator can implement the wrong sign, unit, or source of dependence and still produce a convincing plot. Before running an analysis, predict what this failure would change. After running it, distinguish a software check from a scientific justification.

## Practice and verification

Complete the [exercise](../exercises/models-as-testable-hypotheses.ipynb), then discuss the [interpretation questions](../discussions/models-as-testable-hypotheses.md). Submit a runnable notebook, your assumptions, and a short evidence-based interpretation. The [shared analysis workflow](../guides/analysis-workflow.md) defines the reporting and assessment standard.

For AI assistance, first write your own target and expected behavior. Use generated suggestions as candidates, inspect the code or claims, and retain evidence of the checks you performed. The [AI analysis guide](../guides/ai-assisted-analysis.md) includes a saved-output activity that requires no account or paid service.

## Connection across lessons

Translate the preceding theory into measurements and explicit predictions before organizing the data.

## Earlier lecture resources

The recordings and slides below are retained from the earlier course edition and have not been revised. Use the written chapter, revised notebook, and exercise for current definitions and procedures; earlier examples may conflict with the corrections described here.

## Required readings

[A Survey of Some Fundamental Problems. In Popper, K. (1959). The logic of scientific discovery. Routledge.](https://books.google.com/books?hl=en&lr=&id=LWSBAgAAQBAJ&oi=fnd&pg=PP1&dq=A+Survey+of+Some+Fundamental+Problems.+In+Popper,+K.+(1959).+The+logic+of+scientific+discovery&ots=pBCh1Y-LfM&sig=As904u9ySGdgrjTL8X-HCqsFdco#v=onepage&q&f=false)

[Guest, O., & Martin, A. E. (2023). On logical inference over brains, behaviour, and artificial neural networks. Computational Brain & Behavior, 1-15.](https://link.springer.com/article/10.1007/s42113-022-00166-x)


## Lecture (Video)

[![Models as testable hypotheses](../thumbnails/models-as-testable-hypotheses.jpeg)](https://youtu.be/aJUWPnRpnpQ "Models as testable hypotheses")

## Slides (PDF)

[![Models as testable hypotheses](../thumbnails/models-as-testable-hypotheses.jpeg)](https://github.com/CoAxLab/Data-Explorations/blob/main/book/slides/models-as-testable-hypotheses.pdf "Models as testable hypotheses")
