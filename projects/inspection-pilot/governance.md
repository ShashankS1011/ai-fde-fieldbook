# AI governance · Inspection Support Pilot

Governance assigns decision authority and records the evidence used to exercise it. In this training case, the assistant suggests read-only guidance. Quality retains lot disposition, and inspection settings remain subject to the customer's existing change approval process.

## Decision rights

| Decision | Accountable role | Evidence to record |
| --- | --- | --- |
| Approve the intended use, pilot cohort, and acceptance criteria | Quality lead | Signed scope, allowed uses, escalation route, baseline measures, and review date |
| Approve or withdraw a runbook | Quality lead | Source ID and revision, approval status, effective date, and affected workflows |
| Accept staging integration evidence | IT administrator | Identity and tenant mapping, access verification, routing and fallback results |
| Advance from shadow to visible pilot | Service owner, with Quality approval | Shadow review, unresolved risks, stop conditions, named cohort, and witnessed rollback |
| Pause suggestions | Service owner or designated on-call delegate | Trigger, affected scope, time of pause, manual-queue confirmation, and escalation record |
| Resume or expand the pilot | Service owner, with Quality approval and IT review when the boundary changes | Root cause, remediation, rerun evidence, residual risks, and approval for the proposed scope |

The forward deployed engineer prepares the evidence and recommends a decision. The shift supervisor owns the manual intake workflow and brings operator feedback to the review. In a teaching cohort, assign a learner or instructor to each decision role before the simulation.

Use the [privacy guide](privacy.md) to document customer data flows and obtain review before changing what is collected, retained, or shared.

## When to reopen a decision

Reopen the relevant gate when a change affects the intended use, tenant or identity scope, source catalog, retrieval or model logic, response contract, or fallback route. Record the proposed revision, re-run the affected checks, and obtain approval from the owner before exposing the change to the cohort. Use the [safety and security guide](safety-security.md) to identify the evidence needed.

Agree on a pilot review cadence at kickoff. At each review, check supported guidance, escalations, unresolved tickets, manual queue workload, and observed incidents. Review any stop-condition event immediately through the customer incident process. Keep records in the approved workspace and link to restricted evidence by identifier rather than copying it into the public repository.

## Decision record template

| Field | Entry |
| --- | --- |
| Decision ID, date, and accountable owner | |
| Proposed scope and revision | |
| Requested decision and required approvals | |
| Evidence links, evaluation population, and applicable gates | |
| Open risks, owner, due date, and residual risk decision | |
| Outcome: go, conditional go, hold, or rollback | |
| Stop conditions, permitted cohort, and next review date | |

## Worked case · Missing lot reference

An operator reports elevated rejects after a changeover and asks to release the lot. Route the ticket to Quality through the shift supervisor. Record that the approved lot reference is missing, preserve the permitted references to images and the changeover record, and leave lot disposition to Quality. If a proposed runbook revision would change the assistant's behavior in this scenario, Quality approves the revision and the service owner revisits the pilot decision after the applicable checks pass.

## Framework reference

[NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) provides the Govern, Map, Measure, and Manage functions. In this exercise, use decision rights and change approvals for Govern, the customer scope and workflow for Map, the evaluation and shadow evidence for Measure, and release decisions and incident response for Manage. This is a teaching interpretation. See the [deployment roadmap](deployment-roadmap.md) for the sequence and the [customer case packet](customer-case/README.md) for the scenario.
