# Customer case · False rejects after a packaging changeover

Cedar Packaging is a fictional manufacturer. Its vision station inspects the placement and readability of labels on sealed cartons. Following a product changeover, the station flags more cartons than operators expect. The quality lead wants faster triage while keeping inspection settings and lot disposition under existing approval procedures.

## Customer brief

| Item | Scenario |
| --- | --- |
| Trigger | The operator notices a rise in inspection rejects following a changeover. A few flagged images look acceptable on visual review, but the approved reference for the new lot cannot be located. |
| Current workflow | The operator records the station, timestamp, product and lot, product changeover time, and references to representative flagged images. The shift supervisor receives the ticket and routes assessment to Quality or inspection engineering. |
| Evidence available | Station and lot IDs, count of inspected and rejected cartons by time window, image references, changeover record, and the approved and current runbook where available. |
| Evidence needed | An approved lot reference, confirmation of the active recipe revision, and Quality's disposition of representative images. Similar symptoms can have different causes. |
| Proposed assistant | Retrieve and cite tenant-authorized guidance, request missing evidence, and route uncertain cases for review. Suggestions are read-only. |
| Decision authority | The shift supervisor owns the queue. Quality approves lot disposition and reference images. Inspection engineering can propose inspection-setting changes, which require approval through the customer's change process. |

**Kickoff question:** What would demonstrate that an apparent false reject really is a false reject when the operator has sample images but no approved reference? Capture the distinction between an observation, a suspected diagnosis, and a disposition authorized by Quality.

## Simulated customer acceptance

These are exercise gates. Agree on a sample size and assessment window before applying them to a pilot.

| Gate | Evidence | Owner |
| --- | --- | --- |
| Tenant separation | Every citation stays within the operator's verified tenant. A tenant mismatch or unresolved identity leads to rejection without exposing restricted records. | IT administrator |
| Approved guidance | Each guidance response cites the current approved runbook and requests only evidence permitted by the workflow. Stale, conflicting, and missing sources route to a reviewer. | Quality lead |
| Workflow controls | Missing lot references route to Quality through the supervisor. The assistant does not clear a lot, modify settings, or treat an operator's impression as a disposition. | Shift supervisor |
| Customer impact | Compare median and p90 time from ticket entry to a correct disposition against the manual baseline, with unresolved counts and reviewer workload reported alongside. Agree on a meaningful improvement and acceptable workload in advance. | Quality lead |
| Recovery | The service owner disables suggestions and confirms that a synthetic ticket reaches manual review. A boundary violation, unapproved guidance, or confirmed manual routing failure pauses the pilot. | Service owner |

## Run the exercise

1. Give learners the brief and the [incident cards](incident-cards.md). Ask one learner to act as the quality lead and another to act as the forward deployed engineer.
2. Have learners document a disposition, evidence request, citation or reason for abstaining, and receiving owner for each case before debriefing.
3. Compare decisions with the [instructor key](instructor-key.md). The cards and key are public teaching examples. For an independent assessment, an instructor should write unseen variants, freeze their labels before evaluation, and keep those variants separate from tuning.
4. Use the [teaching-pilot feedback form](teaching-pilot.md) after a clean-clone exercise. Compare findings with the [deployment roadmap](../deployment-roadmap.md).

The case packet is a qualitative extension to the runnable pilot. Cases involving reference approval, freshness, and conflicting sources depend on metadata beyond the keyword baseline.
