# Purpose and limits of the 80-case error analysis

The 80 cases contain 40 incorrect Scope answers and 40 incorrect CRUD answers from an existing test run. Their purpose is to explain observed errors. Initial error categories and explanations were proposed by AI. Raina subsequently reported that she reviewed all 80 cases individually and found no errors requiring correction. The results therefore have human review, with the original assignments retained.

However, the absence of model training does not remove the need to assess the quality of the analysis. The level of verification should depend on the claims made from its results.

## What the review can support

The questions, reference answers, model replies, saved memories, and preceding conversations already exist. The review uses this evidence to classify possible sources of failure. It does not replace the reference answers or change the original QA scores.

The analysis can identify recurring patterns, such as incorrect memory updates, failures to match equivalent descriptions, and the use of rules outside their scope or valid dates. It can also provide examples that help explain the aggregate results. Counts by error category are useful as descriptive findings, provided that uncertain cases remain visible.

## What the review cannot establish

An explanation inferred from a saved reply may be wrong. For example, a single reply may not reveal whether the model failed to understand a synonym or selected the wrong answer after understanding it. These distinctions should not be presented as certain causes.

The two sets were sampled separately from each method's incorrect answers. They are not 40 matched pairs. Their category counts alone cannot establish that one method has a lower overall error rate or a better writing mechanism.

Human review of the proposed explanations has been completed. This is different from two annotators independently assigning labels without seeing each other's answers. The current process supports describing the results as AI-assisted error analysis with item-by-item human review. It does not provide two independent label sets from which to calculate inter-annotator agreement.

## Recommended use

Use the results as error analysis with human review, with the original scores unchanged. There is no need to repeat all 80 cases merely because AI proposed the initial explanations. The 10 cases originally marked as uncertain were included in Raina's full review. Their confidence fields describe the initial AI assessment; they are not estimates of the human reviewer's confidence.

Here, "exploratory" describes the use of the analysis to explain patterns in existing results. It does not mean that the cases lack human review. Human confirmation improves the basis for using these categories, while the limits of the sample and the evidence remain relevant.

The earlier 60-event category audit serves a different purpose: it checks labels in the synthetic dataset. The 80-case analysis explains model failures. It neither replaces that audit nor inherits its agreement statistics.
