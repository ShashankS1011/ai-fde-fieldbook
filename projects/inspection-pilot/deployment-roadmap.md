# Customer deployment roadmap · Inspection Support Pilot

Use this roadmap to decide whether the inspection support assistant is ready to move from a local exercise into customer staging, shadow operation, a limited pilot, and ongoing service. The project currently supplies synthetic replay evidence for teaching. Each customer gate requires evidence from the relevant environment.

Use the [safety and security guide](safety-security.md) to review the operating boundary and collect evidence for each applicable gate.

Use the [governance guide](governance.md) to assign decision rights, record approvals, and decide when to reopen a release gate.

## Stage gates and decision owners

| Stage | Accountable decision owner | Required evidence to advance | Hold or rollback decision |
| --- | --- | --- | --- |
| 1. Agree on scope | Quality lead | Signed workflow scope, approved runbook owners, pilot cohort, baseline measurement plan, and acceptance thresholds | Hold if the manual route, intended operators, or record owner is unresolved |
| 2. Verify staging | IT administrator | Authenticated tenant mapping, expected citation and routing, unknown-operator rejection, duplicate handling, timeout fallback, and a witnessed rollback drill | Hold if a boundary or recovery check fails |
| 3. Run in shadow | Shift supervisor | Candidate decisions reviewed against authorized runbooks, coverage and support evidence by scenario and tenant, and staffing estimates for escalation | Keep the manual route if results miss a gate, reviews are incomplete, or the cohort is poorly represented |
| 4. Run a limited visible pilot | Service owner, with quality lead approval | Named cohort and time window, approved shadow results, active monitoring, manual queue owner, and verified disable procedure | Disable suggestions for the affected cohort when a stop condition is met and verify manual routing |
| 5. Expand and hand off | Quality lead and receiving service owner | Pilot results compared with baseline, documented unresolved tickets and reviewer workload, transferred operations ownership, and approval for the next cohort | Continue the limited pilot, pause expansion, or return to manual routing as the evidence warrants |

At each gate, record the decision, evidence links, revision, accountable owner, unresolved conditions, and review date. See the [pilot packet](../../docs/pilot.md) for example thresholds. Agree on thresholds and sample sizes with the simulated customer before evaluation.

## What engineers do at each stage

1. **Scope:** Walk one ticket through the current process with an operator. Record who approves guidance, what counts as correct disposition, and how unresolved tickets are counted. Confirm that suggestions remain read-only.
2. **Staging:** Draw tenant context from the authenticated session. Use synthetic deliveries to check retry behavior, manual fallback, and the queue acknowledgment. Confirm the service owner can disable suggestions for the cohort and observe a test ticket arrive in the manual queue.
3. **Shadow:** Preserve the existing operator workflow. Sample candidate decisions for reviewer assessment and record answer coverage, supported guidance, escalation recall, and review burden. Compare the sample with the intended pilot cohort.
4. **Visible pilot:** Enable suggestions for one named cohort. Track median and p90 handling time, unresolved tickets, and human review workload alongside guidance quality. Address drift in ticket mix before attributing differences to the assistant.
5. **Handoff:** Ask the receiving owner to identify the deployed version, locate the metrics and runbook, demonstrate disabling suggestions, and assign ownership for procedure updates. Record whether to expand, extend, or end the pilot.

## Stop conditions and recovery

| Trigger | Immediate action | Evidence required before re-entry |
| --- | --- | --- |
| A citation crosses a tenant boundary or an unauthorized suggestion reaches an operator | Disable suggestions for the affected scope, verify manual routing, and escalate to the service and data owners | Document affected scope, verify the fix in staging, and reapprove the cohort |
| Approved guidance becomes stale or an unsupported answer reaches operators | Withdraw the affected guidance or disable suggestions where the impact cannot be isolated | Quality lead reapproves the runbook and reviews a representative replay |
| Manual routing fails, or backlog exceeds the agreed operating threshold | Pause the pilot and use the established manual intake procedure | Confirm manual queue recovery, clear the backlog, and validate staffing and fallback checks |

## Practice the release review

Run the replay from the repository root:

```bash
python -m fde.pilot --output pilot-evidence.json
```

Review the same ticket across the shadow, pilot, and manual phases. Use [the project walkthrough](README.md) to verify tenant scoping, escalation, and recovery in the simulation. Then write a release decision using the [delivery workbook](../../training/delivery-workbook.md). State which gate the evidence supports and identify the real identity, queue, review, and timing evidence still needed for customer use.
