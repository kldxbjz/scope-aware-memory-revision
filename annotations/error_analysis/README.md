# Error-attribution files

The original fixed packets contain 40 wrong probes per arm from `runs/test_p12_sft_s0`. The raw samples, packets, and blank human templates are preserved.

The 2026-11-28 follow-up snapshot is available in:

- [Purpose and limits of the error analysis](../../docs/error_analysis_rationale.md)
- [Summary and limits](../../results/error_attribution_summary_2026-11-28.md)
- [All 80 case explanations](attribution_cases_2026-11-28.md), using S01–S40 and C01–C40 in original packet order
- [Scope labels](labels_scope_AI_Codex.json) and [CRUD labels](labels_crud_AI_Codex.json), retaining the original item IDs and six allowed categories
- [Evidence, confidence, and auxiliary flags](attribution_evidence_AI_Codex.json)
- [Machine-readable counts](../../results/error_attribution_2026-11-28.json)

Raina reported on 2026-11-28 that she reviewed all 80 proposed categories and explanations individually and found no errors requiring correction. The original assignments are retained. This is AI-assisted error analysis with item-by-item human review; it is not two independent human annotations. The initial confidence fields remain unchanged and describe the initial assessment.

The snapshot does not change the original evaluation scores, reference answers, training labels, or the separate 60-event category audit. No inter-annotator agreement statistic is available for this error analysis. Do not populate the report's human-agreement placeholders from these files.
