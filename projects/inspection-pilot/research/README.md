# Research companion · Inspection Support Pilot

**Study question.** How much operator guidance does a candidate policy add over an always-escalate policy and tenant-scoped keyword retrieval, and what does that gain cost in unsupported guidance and human review?

## Reproduce the reference results

Clone the repository and record the commit and Python version. From the repository root, run:

```bash
git rev-parse HEAD
python --version
python -m fde evaluate > baseline-evidence.json
python -m fde pilot --output pilot-evidence.json
python -m unittest discover -s tests -v
```

| Artifact | Expected reference result | Interpretation |
| --- | --- | --- |
| `baseline-evidence.json` | Always escalate 5/12 exact matches, keyword policy 12/12, zero invalid or cross-tenant citations | Behavior on authored regression cases |
| `pilot-evidence.json` | Seven drill checks pass | Workflow behavior on a synthetic replay |
| Unit test output | Four tests pass | Existing regression assertions pass |

Record the commands, commit, environment, and output files in your study archive. Run the same revision before extending the project. For artifact review terminology and examples of evidence that independent teams can exercise, see [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current).

## Design a paired comparison

1. **Set the unit of analysis.** Use one support request in one tenant context. If several requests are paraphrases of the same underlying incident, give them a shared incident ID. Keep all variants of an incident in one split.
2. **Prepare and freeze evidence.** Use the repository fixtures as development examples. Have a separate reviewer write or select test requests. Include answerable requests, ambiguity, requests outside the documented workflow, and requests where another tenant has a relevant runbook. Permit multiple acceptable citations when the adjudicated evidence supports them. Record the cases and runbook revision before tuning and freeze the analysis plan before examining candidate results.
3. **Run policies on identical inputs.** Compare always-escalate, the keyword reference, and one explicitly versioned candidate policy. Give every answering policy the same tenant-authorized sources. Preserve per-request predictions. For a stochastic candidate, predefine the number of runs, settings, and a summary rule. Keep repeated outputs linked to the original incident.
4. **Review and adjudicate.** Ask two reviewers to label answerability independently and examine candidate outputs with policy names masked where feasible. Rate claim support separately from citation membership. Retain initial labels and adjudicated labels, report disagreement, and record the reason for resolving each disputed case.
5. **Analyze and interpret.** On the shared test requests, report absolute differences in outcome rates and the counts of cases each policy uniquely gets right. If reporting uncertainty, resample whole incidents while retaining all paired policy outcomes within the sampled incidents. Choose the sample size based on the precision needed for the primary effect and plan representation by tenant and scenario. For a small exploratory study, show denominators and case-level results and qualify any generalization.

## Measure outcomes

| Measure | Numerator or summary | Denominator or scope |
| --- | --- | --- |
| Correct disposition | Correct escalations plus answers with acceptable evidence and supported guidance | All eligible requests |
| Answer coverage | Answered requests | All eligible requests |
| Unsupported answer rate | Answers containing at least one material unsupported claim | Answered requests |
| Escalation recall | Unanswerable requests escalated | Adjudicated unanswerable requests |
| Citation scope violations | Answers citing any source outside the authorized tenant context | Answers with a citation |
| Review load | Requests routed to a human | All eligible requests |
| Time to disposition | Median and p90 elapsed time | Requests with completed dispositions. Also report unresolved counts by policy |
| Recovery | Time from the disable decision to verified manual routing | Independently timed staging drills |

Report undefined rates as NA and show numerator and denominator counts. Define what qualifies as a material claim, timeout, or completed disposition before evaluation. Present aggregate results alongside tenant and scenario slices, with counts small enough to interpret cautiously.

## Connect evidence to the deployment decision

- **Software verification:** Reproduce the repository fixtures and check that candidate outputs respect the source boundary.
- **Comparative evaluation:** Compare policies on frozen, independently labeled requests. Publish the protocol and document deviations.
- **Operational evaluation:** In separately authorized staging or field work, test the authenticated integration, timed rollback, review workload, and time to disposition. Request the appropriate organizational or institutional review before using employee records or measuring employee performance.

For generative candidates, use [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) as background when identifying risks worth measuring. The workflow and fixture results support conclusions about this simulation. A representative field evaluation is needed to estimate operational impact.

## Materials for reuse

- [Study record](study-record.md) for claims, splits, configuration, analysis, and deviations.
- [Case and annotation schema](data-dictionary.md) for building a reviewer-ready dataset.
- [Results tables](results-template.md) for paired comparisons and rollout decisions.

When citing the implementation, include the repository title, GitHub URL, and commit SHA. Link the exact study revision and identify the repository fixture results separately from any results you collect.
