# Discussion: Regularized regression

1. Verify disjoint row identifiers, compare coefficient stability, and interpret shrinkage separately from feature selection. Which assumption is most important, and how could you challenge it?
2. Consider this failure: Negative R indices specify exclusions; they are not row identifiers that can safely be sampled as a test set. Hyperparameter selection must not depend on final test outcomes. Describe evidence that would detect it and evidence that would not.
3. A collaborator or AI assistant produces a confident answer to the chapter’s question. What independent check would you perform before accepting it? Explain what remains uncertain even if the check passes.
4. Use the preceding model-selection framework and compare penalization with dimension reduction next. Identify one conclusion from the previous material that remains valid and one that needs an additional condition here.
