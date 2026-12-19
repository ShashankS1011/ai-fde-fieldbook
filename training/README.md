# Step-by-step AI Forward Deployed Engineering training

**Outcome:** Deliver an AI-assisted inspection support workflow and defend a customer rollout decision with evidence. Forward Deployed Engineering (FDE) combines hands-on implementation with customer discovery, integration, adoption, and operational handoff. In this course, you play the engineer embedded with a manufacturing quality team.

**Format:** Eight sessions of roughly 60–120 minutes, plus capstone preparation. Work alone or pair with someone playing the customer. The labs use Python 3.11+, Git, and synthetic data. The core course runs locally without API keys. A live model integration is optional.

See the [learning roadmap](roadmap.md) for pacing, milestone evidence, and post-capstone paths.

| Session | Work | Evidence |
| --- | --- | --- |
| 1 | Discover the customer workflow | Discovery brief and process map |
| 2 | Turn needs into acceptance criteria | Release gates and baseline measurement plan |
| 3 | Run and extend the vertical slice | Verified response examples and a new runbook |
| 4 | Compare policies on held-out cases | Per-case evidence and paired results |
| 5 | Integrate the workflow at the customer boundary | Interface contract and integration checks |
| 6 | Execute shadow, pilot, and rollback drills | Pilot evidence JSON and a release decision |
| 7 | Diagnose service behavior and prepare handoff | Operating runbook and incident drill record |
| 8 | Demo the delivery and defend the decision | Capstone evidence packet |

Use the [delivery workbook](delivery-workbook.md) to record your work. Keep learner-specific notes and generated output in your own working directory or branch.

## Session 1 · Discover the customer workflow

1. Read the [inspection support scenario](../projects/inspection-pilot/README.md). Treat Cedar and Maple as separate customer tenants with separate procedures.
2. Interview the simulated operator, shift supervisor, and quality lead. Ask each person to walk through the last inspection issue, show where guidance came from, and describe who owned the next action. Ask the IT administrator how the system identifies the operator and assigns a tenant.
3. Map the current flow: issue observed → ticket entered → guidance found or escalated → disposition recorded. For each step, write the owner, input, decision, and failure path.
4. Agree on the first deliverable. In this project it is cited, read-only guidance for approved runbooks, with unresolved questions sent to a supervisor.
5. Read the scope back as a customer-facing statement: “When an operator reports an inspection issue, the service will suggest applicable guidance or route the request for review. The quality team retains approval of operating procedures.”

**Submit:** One page with the current workflow, roles, success measure, scope, and three unresolved questions. Completion gate: a peer can identify who receives an ambiguous ticket without asking you.

## Session 2 · Write a measurable acceptance plan

1. Turn stakeholder requests into checks. For example, “operators must see the correct procedure” becomes “a blur request from Cedar cites `rb-01`, and the same request from Maple cites `rb-04`.”
2. Write at least one expected outcome each for an answerable request, ambiguous request, out-of-scope request, unknown operator, and duplicate delivery.
3. Define a customer outcome such as time from ticket entry to correct disposition. Record the clock start, end event, treatment of unresolved requests, collection period, and owner. Define one adoption measure, such as the proportion of eligible tickets where an operator views a suggestion.
4. Compare your draft with the [pilot packet](../docs/pilot.md). Agree on which requirements block release and which can be tracked during the pilot.
5. Separate fixture checks from customer outcome criteria. Use fixture checks for functional correctness and a separate measurement plan for handling time and adoption.

**Submit:** An acceptance matrix with owners, evidence, and release gates. Completion gate: every gate can be evaluated from an observable result or a named evidence artifact.

## Session 3 · Run and extend the vertical slice

1. Clone the repository and verify your environment.

   ```bash
   git clone https://github.com/araftari/ai-fde-fieldbook.git
   cd ai-fde-fieldbook
   python --version
   python -m unittest discover -s tests -v
   ```

   If your installation exposes Python as `python3`, use `python3` throughout. Run the remaining commands from the repository root.

2. Trace the same symptom across both tenants and then try an ambiguous query.

   ```bash
   python -m fde ask --tenant cedar "The image is blurry"
   python -m fde ask --tenant maple "The image is blurry"
   python -m fde ask --tenant cedar "Blurry frames"
   ```

   Expect Cedar citation `rb-01`, Maple citation `rb-04`, and an escalation with a null citation. In [the policy code](../fde/service.py), trace filtering, scoring, and the tie decision in that order.

3. On a learner branch, add a synthetic Cedar runbook to [the runbook catalog](../data/runbooks.json). Use a distinct term such as `glare`, an unused ID, and approved guidance that asks an operator to capture an example and route it for quality review.
4. Verify that Cedar's glare query cites the new runbook and Maple's glare query escalates. Add both cases to the development fixture with unique case IDs, expected dispositions, and citations. Run `python -m fde evaluate` and `python -m unittest discover -s tests -v` again.

**Submit:** CLI outputs for the original queries, your changes, and a short decision record explaining why the baseline abstains on ties. Completion gate: the original checks and your two new checks pass.

## Session 4 · Evaluate before proposing a change

1. Capture the reference behavior with `python -m fde evaluate > baseline-evidence.json`. On the unmodified fixture, expect 5/12 exact matches for always-escalate and 12/12 for keyword retrieval. A branch extended in Session 3 will have different counts.
2. Ask a peer to write and label a small set of new requests, with the expected disposition and acceptable citations, before you tune a candidate. Include novel wording, ambiguous requests, and incidents outside the tenant's catalog. Keep paraphrases of the same incident together and freeze the case set before running the comparison.
3. Compare always-escalate, the existing keyword policy, and a candidate such as a synonym mapping developed with separate examples. To take the model extension, keep the same input/output contract, pass only eligible runbooks, validate citation membership, and have a reviewer check whether the cited runbook supports the claims. Follow the [model lab](../docs/labs.md) and use synthetic data.
4. Run each policy on the same frozen requests. Record per-case disposition, citation, support judgment, and route. Summarize exact matches, answer coverage, unsupported answers, and human review load with denominators. Use the [research companion](../projects/inspection-pilot/research/README.md) for a paired outcome table and annotation template.
5. Review the disagreements. For example, a synonym can make the candidate answer more often while also increasing ambiguous matches. State which evidence would justify a rollout.

**Submit:** A fixture manifest, paired results table, and three annotated disagreements or representative cases if policies agree. Completion gate: another learner can repeat the evaluation from the recorded revision and frozen inputs.

## Session 5 · Design the customer integration

1. Sketch the boundary from ticketing platform to identity resolution, tenant-scoped retrieval, decision, and supervisor queue. The pilot's operator map represents upstream identity claims. Define how a real integration would obtain tenant context from an authenticated session.
2. Specify the contract: ticket ID, authenticated actor, question, decision, citation, route, and correlation ID. Document allowed outcomes and what the ticketing system does after each one.
3. Inspect [the pilot runner](../fde/pilot.py) and [its ticket fixture](../projects/inspection-pilot/tickets.json). Explain why an exact retry is deduplicated and why conflicting payloads with the same ticket ID require review.
4. Define staging checks for tenant-scoped routing, unknown identities, duplicate delivery, and a simulated timeout. Describe the expected manual route for a timeout. Identify which behaviors are exercised by the in-memory replay and which require integration with a real queue or identity provider.

**Submit:** A one-page interface contract and staging checklist. Completion gate: a peer can implement a mock client from your contract and predict its behavior for both answers and escalations.

## Session 6 · Run shadow, pilot, and rollback

1. Generate the evidence bundle.

   ```bash
   python -m fde.pilot --output pilot-evidence.json
   python -m json.tool pilot-evidence.json
   ```

2. Locate `T01` in each phase. In shadow, the candidate may cite `rb-01` while the route remains `human_queue`. In pilot, the route is `operator_suggestion`. In manual mode after rollback, the route returns to `human_queue` and the citation is null.
3. Inspect `T03`, the duplicate ticket, and `T-unknown`. Confirm escalation, duplicate suppression, and rejection. Expect seven named checks to pass.
4. In a copy of the scenarios or a learner branch, deliberately change one expected citation to an incorrect ID. Rerun the drill and verify that `expected_pilot_outcomes` fails and the program exits with code 1. Restore the expected citation and rerun.
5. Write a release recommendation. Example: authorize further staging with simulated data, and require real identity and queue checks before customer-facing rollout.

**Submit:** Passing evidence JSON, the observed failed check from the controlled exercise, and a one-paragraph release decision. Completion gate: you can explain the difference between a shadow decision and an operator-visible suggestion.

## Session 7 · Prepare operations and handoff

1. Propose a service dashboard with ticket volume, route counts, escalation rate, service errors, and latency by outcome. For each measure, state the alert owner and what action a threshold breach triggers. Use correlation IDs to trace requests without logging raw questions by default.
2. Write a short response procedure for a stale runbook or rising manual review backlog. Include the trigger, the person who disables suggestions, verification using a test ticket, and how the team approves reactivation.
3. Conduct a tabletop drill: a quality lead flags a stale runbook, the service owner declares rollback, and a second learner confirms manual routing from the instructions. Record who acted, what evidence was checked, and what remains to be verified in real staging.
4. Hand your runbook to another learner. Ask them to name the running revision, locate the evidence, and describe how they would disable suggestions and verify recovery.

**Submit:** Monitoring plan, rollback runbook, and handoff record. Completion gate: another learner can walk through the procedure without relying on your narration.

## Session 8 · Present the capstone and transfer ownership

1. Package your discovery brief, acceptance matrix, contract, pinned revision, paired evaluation, pilot evidence, and operating runbook.
2. Give a ten-minute customer demo. Spend two minutes on the workflow, three on a cited answer and an escalation, two on what the evaluation showed, two on rollback, and one on the release decision.
3. Ask the simulated customer to choose go, conditional go, or no-go for a named scope. Record the decision, conditions, owners, and next review date.
4. Review the [100-point capstone rubric](../docs/assessment.md). Have a peer reproduce the baseline and replay before signing the handoff.

**Submit:** A capstone evidence packet and a one-page decision memo. Completion gate: another engineer can run the demo from a clean clone, locate the evidence supporting the decision, and identify who owns the next step.
