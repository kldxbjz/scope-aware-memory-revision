# Purpose and limits of the 80-case error analysis

The 80 cases contain 40 incorrect Scope answers and 40 incorrect CRUD answers from an existing test run. Their purpose is to explain observed errors. An AI review is suitable for this exploratory analysis, and a new set of human reference answers is not required before the review can begin.

However, the absence of model training does not remove the need to assess the quality of the analysis. The level of verification should depend on the claims made from its results.

## What the review can support

The questions, reference answers, model replies, saved memories, and preceding conversations already exist. The review uses this evidence to classify possible sources of failure. It does not replace the reference answers or change the original QA scores.

The analysis can identify recurring patterns, such as incorrect memory updates, failures to match equivalent descriptions, and the use of rules outside their scope or valid dates. It can also provide examples that help explain the aggregate results. Counts by error category are useful as descriptive findings, provided that uncertain cases remain visible.

## What the review cannot establish

An explanation inferred from a saved reply may be wrong. For example, a single reply may not reveal whether the model failed to understand a synonym or selected the wrong answer after understanding it. These distinctions should not be presented as certain causes.

The two sets were sampled separately from each method's incorrect answers. They are not 40 matched pairs. Their category counts alone cannot establish that one method has a lower overall error rate or a better writing mechanism.

The current review also does not provide independent human validation. No human agreement statistic should be reported for these labels without a separate annotation process.

## Recommended use

Use the results as an exploratory error analysis, with the original scores unchanged. There is no need to repeat all 80 cases with two human annotators for this limited purpose. If time allows, prioritize the 10 cases marked as uncertain for a human check. If they remain unchecked, retain their uncertainty and avoid conclusions that depend on their precise categories.

The earlier 60-event category audit serves a different purpose: it checks labels in the synthetic dataset. The 80-case analysis explains model failures. It neither replaces that audit nor inherits its agreement statistics.
