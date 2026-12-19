# Pilot packet

## Acceptance matrix

Thresholds below are training examples. The simulated customer and delivery owner should agree on the measures and sample plan before a pilot.

| Requirement | Example criterion | Evidence | Owner |
| --- | --- | --- | --- |
| Tenant scoping | Every tested answer cites a runbook for its authenticated tenant | Integration checks with two tenants | IT administrator |
| Supported guidance | At least 95% of answered held-out cases are judged supported | Blinded reviewer labels and adjudication | Quality lead |
| Escalation | At least 95% of unanswerable held-out cases escalate | Labeled out-of-scope and ambiguity cases | Shift supervisor |
| Workflow impact | Lower median handling time with p90 and unresolved counts reported | Matched pilot and baseline cohorts | Quality lead |
| Recovery | Manual routing confirmed within five minutes of disable decision | Timestamped staging drill | Service owner |

Specify sample counts, confidence intervals where appropriate, and whether a failed check blocks launch. Capture the reason whenever a reviewer changes a label.

## Operating procedure

1. Record the deployed revision, fixture revision, runbook revision, and pilot cohort.
2. Monitor counts of requests, answers, escalations, and errors, plus latency by decision and tenant. Use correlation IDs and avoid storing raw questions by default.
3. If the service owner declares rollback, disable suggestions, confirm manual routing with a synthetic ticket, and retain relevant operational evidence.
4. Identify the affected time window and releases. Re-run held-out checks and the staged rollback drill before requesting re-approval.
5. Record the owner and due date for each open issue. Hand over the dashboard, release settings, response procedure, and customer decision notes.

## Decision record

Record the proposed scope, alternatives considered, evidence by criterion, failed checks and constraints, the release decision, and the next review date. Put the approver’s role beside each decision and the remediation owner beside each condition.
