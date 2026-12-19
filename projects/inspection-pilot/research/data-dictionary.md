# Case and annotation schema

You can implement these three logical tables in CSV, JSON, or a spreadsheet. Use synthetic identifiers.

| Table | Grain | Fields |
| --- | --- | --- |
| Cases | One request | `case_id`, `incident_id`, `split`, `tenant`, `scenario`, `question`, `source_revision` |
| Predictions | One policy attempt for one case | `prediction_id`, `case_id`, `policy_id`, `attempt`, `decision`, `citation_ids`, `guidance`, `route`, `elapsed_ms`, `error_code` |
| Reviews | One review or adjudication of a case or prediction | `case_id`, optional `prediction_id`, `reviewer_id`, `is_adjudication`, `answerability`, `acceptable_citation_ids`, `claim_support`, `rationale` |

Use stable case IDs and keep related paraphrases together by incident ID. Use `answer` or `escalate` for eligible request decisions. Record invalid identity and integration errors separately from answerability. For answerability, use `answerable`, `unanswerable`, or `uncertain`. Adjudicate uncertain labels or report them as a distinct group. For claim support, use `supported`, `unsupported`, or `not_applicable`. Preserve uncited claims in the guidance field so reviewers can assess them.

A case-level review establishes the expected disposition and acceptable sources. A prediction-level review judges the claims actually produced by the system. Match adjudicated case labels by case ID and prediction reviews by case ID and prediction ID. For predictions, use the combination of policy ID, case ID, and attempt as the unique ID.
