# End-to-end project · Inspection support pilot

**Your assignment:** Work with two synthetic manufacturers to pilot an assistant that helps inspection operators find the right runbook or send the ticket to a human reviewer. Own the delivery from the first customer meeting through rollback and handoff.

Use the [customer deployment roadmap](deployment-roadmap.md) as the release review checklist for staging, shadow operation, the limited pilot, and handoff.

Use the [customer case packet](customer-case/README.md) to practice discovery and triage when a packaging changeover produces apparent false rejects.

## 1. Discover the workflow

Cedar and Maple use separate operating procedures. An operator submits a short description when an inspection issue appears. The quality lead owns the runbooks, the shift supervisor owns the manual queue, and the IT administrator owns the identity integration.

At kickoff, ask a shift supervisor to walk through a blurry image, an ambiguous symptom, and a ticket that falls outside inspection support. Record the current routing decisions and how the team verifies them. The starting scope is read-only operator guidance. Inspection settings and workstation controls are outside the project scope.

## 2. Define acceptance before implementation

| Customer requirement | Evidence in the simulation |
| --- | --- |
| Give the correct guidance when the runbook is clear | Compare each pilot decision and citation with the scenario fixture |
| Keep runbooks scoped to the operator's tenant | Replay the same question as two operators and check the citations |
| Escalate ambiguity or missing guidance | Verify that the applicable cases reach the human queue |
| Keep the current workflow during shadow mode | Verify that authorized tickets keep their manual route |
| Process a retry once | Replay an identical delivery and count unique output records |
| Reject an unknown operator | Check rejection in shadow, pilot, and manual modes |
| Restore manual routing during rollback | Disable suggestions in the replay and check the resulting routes and citations |

Before a real pilot, have the quality lead and service owner define the sample plan, staffing and escalation expectations, and thresholds for unsupported answers, time to disposition, and rollback time.

## 3. Reproduce the build and replay

From the root of the repository:

```bash
python -m unittest discover -s tests -v
python -m fde evaluate
python -m fde.pilot --output pilot-evidence.json
```

The standard-library pilot runner reuses the fieldbook's runbook policy. Its operator-to-tenant map simulates identity claims already resolved by an upstream system. Ticket and queue records are simulated in memory. The output excludes raw questions and distinguishes internal decisions from the route visible to the operator.

| Phase | What happens in the replay |
| --- | --- |
| Shadow | Record candidate decisions and retain manual routing |
| Pilot | Show valid suggestions and route unresolved tickets to a human |
| Rollback | Switch authorized tickets to manual routing with citations disabled |

Inspect ticket T01 and T02 for tenant-specific citations. Check T03 through T05 for escalation. Compare T01 across the three phases to see the suggestion appear only in pilot mode. The runner exits with code 1 if any drill check fails.

## 4. Exercise incident response and handoff

**Scenario:** During the pilot, the quality lead reports that an approved runbook needs review. The service owner disables suggestions, and the supervisor verifies the manual queue. Replay the drill and attach the evidence to your decision memo.

| Role | Handoff check |
| --- | --- |
| Quality lead | Can locate the runbook cited by a sample ticket and identify its approval owner |
| Shift supervisor | Can identify unresolved cases and continue the manual workflow |
| IT administrator | Can explain where tenant context is resolved and how unknown operators are handled |
| Service owner | Can disable suggestions, confirm manual routing, and assign follow-up work |

### Worked release decision

**Decision:** Approve the next staging exercise. The six authored scenarios pass their expected outcome checks. The unknown operator is rejected, the retry is suppressed, and the rollback replay restores manual routing. The IT administrator still needs to validate real identity and queue integrations. The quality lead needs held-out review evidence, and the service owner needs a timed staging rollback drill before approving a customer-facing pilot.

### Learner submission

Submit a discovery brief, acceptance matrix, the generated JSON evidence, an annotated trace for one escalated ticket, and a one-page release decision with owners. To deepen the exercise, introduce a new scenario that challenges the current retrieval policy and explain the operational effect of its failure. Grade the submission with the [capstone rubric](../../docs/assessment.md).

## Research and teaching extension

Use the [research companion](research/README.md) to reproduce the reference results, design a paired policy comparison, and document reviewer judgments and the limits of the evidence. It includes study, annotation, and reporting templates.
