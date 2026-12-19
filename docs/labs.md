# Guided delivery labs

## 1. Discovery and acceptance

Roles include the quality lead as sponsor, a shift supervisor as workflow owner, an operator as primary user, and an IT administrator as integration owner. Interview each role in a simulated stakeholder review. Ask for one recent incident, the current decision path, how ownership changes across shifts, and the documentation an operator can use. Record disagreements as open decisions with owners.

Produce a one-page brief with workflow boundaries, data access, success measures, and permission to start a pilot. Establish a baseline for median and p90 time from question entry to a correct cited answer or completed escalation. Include unresolved requests in the outcome accounting. Define what happens when a runbook is obsolete and who owns corrections.

## 2. Deterministic baseline

Run the four README commands. Inspect how tenant filtering precedes scoring. Add a paraphrase with zero term overlap and an ambiguous request with equally strong signals. Predict both outcomes before running the evaluator. Determine whether fixing each case through keywords would improve coverage or increase false answers elsewhere.

Write a decision record covering the candidate policies, what each costs to operate, and evidence that would warrant changing the baseline. Report exact decision/citation match, valid citation rate among answers, answer coverage, and manual review load. State each metric's denominator.

## 3. Model-backed comparison

Keep the same input and output contract. Build a candidate that receives only runbooks selected from the caller's tenant. Generate a concise proposed answer with a source ID, check the source ID against the eligible set, and escalate when the candidate cannot support its response. Ask a reviewer to assess whether each claim is supported by the cited source. Citation membership alone measures a different property.

Build a new set with reviewer-written paraphrases, noisy inputs, multiple topics, stale references, and legitimate out-of-scope requests. Keep development cases separate from the frozen evaluation set. Compare the always-escalate, keyword, and model-backed policies on identical cases. Record model version, retrieval configuration, fixture version, decision, citation, elapsed time, and estimated usage cost. If repeated model calls produce different answers, report disagreement and the number of repeats. Do not send customer records or real operational data to a provider during this exercise.

## 4. Integration and deployment

Draft the service contract for the customer’s ticketing interface. Specify identity-to-tenant mapping, the request timeout, the response schema, service-error handling, retry behavior, and a correlation ID. Use synthetic tickets in staging. Check that upstream timeouts hand the ticket to a human and duplicate deliveries do not create duplicate review tasks.

Simulate a canary with a specified pilot cohort. Start in shadow mode, where reviewers compare output with their existing process. Move to visible suggestions only after the release owner approves the evidence. Introduce an ordinary service fault such as a simulated provider timeout. Measure time to detect, disable suggestions, and confirm that manual routing continues.

## 5. Customer review and handoff

Run a 15-minute review. Demonstrate a cited answer, a correct escalation, a tenant-scoped answer, and the fallback drill. Present held-out performance, failure slices, outstanding issues, and recommended release conditions. Have a second learner act as the receiving owner and use the runbook to identify the active version, disable suggestions, and locate one sample trace. Record a go, conditional go, or no-go decision with named owners and deadlines.

### Research extension

Test whether improved answer coverage changes reviewer workload once unsupported answers and escalations are included. Define the unit of analysis before collecting examples, compare policies on paired requests, and report uncertainty alongside effect sizes. Describe the limitations of drawing conclusions from synthetic requests.
