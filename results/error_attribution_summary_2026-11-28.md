# Error analysis

We examined 40 incorrect answers per method from the SFT seed-0 test run. Each case received one error category and was reviewed by one author.

| Error category | Scope | CRUD |
|---|---:|---:|
| Writing | 7 | 8 |
| Wording match | 8 | 3 |
| Answer reasoning | 22 | 27 |
| Data | 0 | 0 |
| Executor rejection | 0 | 0 |
| Other | 3 | 2 |
| Total | 40 | 40 |

Reading errors accounted for 30 of the 40 reviewed cases in each method. Scope had more wording-match errors, while CRUD had more answer-reasoning errors.

## Recurring patterns

1. **Readers used preferences outside their valid dates, even though the dates were stored correctly.** The memory contained the correct dates, but the reader applied the rule outside its valid period. In S04 and C06, an August 12 query received the rotating-group handoff preference that began on August 13. S30 showed the opposite error at the end of a period: the reader treated the last included day as if the rule had already expired.

2. **Readers applied rules for a specific situation to ordinary occasions or to a different situation.** Readers sometimes used a specific rule for an ordinary occasion or for a different situation. In S15 and C10, the default caption layout was a narrow right column, but the reader selected a centered layout reserved for specific figure shapes. In C40, the reply explicitly stated that the standing-desk rule did not apply, yet returned that rule's value.

3. **Readers failed to find a stored preference when the question described the same situation in different words.** In S08 and S29, the reader failed to connect 'lower floor' with 'ground-floor'. C02 similarly failed to match 'shorter platform' with 'low platform'. The replies explicitly claimed that no matching record existed, although the relevant preference was stored under an equivalent description.

4. **Writers stored one-time choices as ongoing preferences, overwrote defaults, or changed the wrong memory record.** In S14 and C27, the writer saved a choice intended for a single occasion as an ongoing preference. Other writing errors affected the wrong record. In S17 and C18, an update to the general handoff preference changed a scratch-paper record. In C08, a preference for wide-bag use overwrote the default that should also have remained available for other situations.

5. **Some replies were scored as incorrect after paraphrasing the correct option, omitting a required detail, or stopping before a final answer.** S01, S07, and S38 used wording close to the correct option but were scored as incorrect. C32 omitted the downward-pitch detail from a whistle preference, so its shorter answer was not clearly equivalent. C07 ended mid-sentence without a final 'Answer' line. Its saved prediction matched an option that the reply had already ruled out. The available trace does not establish whether the reply reached the token limit.

[Case explanations](../annotations/error_analysis/attribution_cases_2026-11-28.md) | [Scope labels](../annotations/error_analysis/labels_scope.json) | [CRUD labels](../annotations/error_analysis/labels_crud.json)
