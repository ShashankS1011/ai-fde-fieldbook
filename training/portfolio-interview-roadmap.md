# FDE Portfolio and Interview Roadmap

Turn your [inspection support pilot](../projects/inspection-pilot/README.md) into a portfolio case that shows how you scoped a customer problem, implemented a workflow, evaluated it, and defended a release decision. Use a single coherent case across your GitHub project, demo, and interview.

## 1. Pick the work you can defend

Write a one-line case summary: “I scoped and evaluated a simulated inspection support workflow that suggests tenant-specific runbook guidance and routes unresolved requests to a human.”

List your contributions beside the relevant commit or artifact. Examples include adding a runbook and tests, comparing a retrieval candidate, writing the integration contract, or rehearsing rollback. If you used the supplied reference implementation, identify it and describe your changes. Use “simulated,” “staging,” or “production” according to the environment you actually exercised. Report customer impact only when you have evidence from that customer workflow.

## 2. Assemble the evidence

| Artifact | What a reviewer should be able to verify |
| --- | --- |
| One-page case study | Customer workflow, scope, your role, one engineering trade-off, and your release decision |
| Runnable repository | Setup commands, pinned commit, synthetic fixtures, tests, and a demo that works from a clean clone |
| Architecture decision record | Two plausible options, constraints, selected approach, and evidence that could change the decision |
| Evaluation summary | Dataset origin, denominators, baseline and candidate, failure examples, and limits on generalization |
| Pilot and handoff evidence | Shadow, pilot, and manual routing traces, release gate owners, and open staging work |

Use the [delivery workbook](delivery-workbook.md) for the decision record and the [research companion](../projects/inspection-pilot/research/README.md) for evaluation reporting. For an evaluation you did yourself, link the exact revision and fixture used. The shipped 12-case baseline and seven replay checks describe the reference artifact. Keep those counts distinct from results you generate on new cases.

## 3. Record a five-minute walkthrough

| Time | What to show |
| --- | --- |
| 0:00–0:45 | The operator workflow and why the first pilot focuses on read-only support |
| 0:45–2:00 | The same blurry-image query for Cedar and Maple, with different tenant-specific citations |
| 2:00–2:45 | An ambiguous request that escalates, and how reviewers handle the escalation |
| 2:45–4:00 | The same ticket in shadow, visible pilot, and manual modes, with the route changing as intended |
| 4:00–5:00 | Your release decision, its evidence, and one requirement before customer launch |

Rehearse from the repository root:

```bash
python -m fde ask --tenant cedar "The image is blurry"
python -m fde ask --tenant maple "The image is blurry"
python -m fde ask --tenant cedar "Blurry frames"
python -m fde pilot --output pilot-evidence.json
```

In the evidence file, use ticket `T01` to walk through the three phases. Keep the command output available for a live interview and make the recorded demo optional for readers who prefer to run it themselves.

## 4. Prepare interview stories

Answer each question with the customer constraint, your decision, the evidence, and the next decision. Adapt the practice answers to the work you actually did.

| Interview prompt | Practice answer to adapt | Evidence to offer |
| --- | --- | --- |
| How did you decide what to build first? | “I scoped the first slice to finding approved inspection guidance. Ambiguous requests continue through the supervisor queue. That gave the team a concrete workflow and a way to test acceptance.” | Discovery brief and acceptance matrix |
| Why begin with keyword retrieval? | “It gave me a reproducible baseline and explicit abstention on tied or missing matches. I would test a model-backed candidate on held-out paraphrases and compare unsupported guidance and review workload before recommending a change.” | Decision record and paired evaluation |
| How did you handle tenant boundaries? | “The local replay resolves simulated operator identity before selecting tenant runbooks. For staging I specified authenticated tenant context and a test that the same symptom retrieves separately authorized guidance.” | Tenant-specific traces and interface contract |
| Would you launch this for a customer? | “I would approve the next staging exercise. The reference replay verifies expected synthetic routing and fallback. A customer-facing pilot still requires validated identity and queue integrations, independently reviewed evaluation cases, and a timed staging rollback.” | Release memo and [deployment roadmap](../projects/inspection-pilot/deployment-roadmap.md) |
| Tell me about a failure you diagnosed. | “I can show a controlled failed check and explain which output it caught. For a real incident story, I would use an incident I actually handled and describe the mitigation I owned.” | Failed and passing traces, test change, and resolution notes |

For system design interviews, be ready to sketch identity resolution, eligible source selection, response and citation validation, manual queue behavior, and operational monitoring. Explain what happens when the provider or queue times out. State which behavior your implementation exercises and which is specified for future staging.

## 5. Publish a concise portfolio entry

Start with the problem and your role, link the runnable demo and evidence, then state the resulting decision. A sample entry for someone who completed the reference training:

> Reproduced and extended a simulated manufacturing inspection support workflow. Demonstrated tenant-scoped citations, ambiguous-request escalation, and rollback to manual routing. Documented the evidence and integration requirements for a customer-facing pilot.

Before publishing, ask a peer to run the demo from a clean clone and challenge one claim. Revise the case if a headline, résumé bullet, or interview answer goes further than the evidence supports.
