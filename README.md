# AI Forward Deployed Engineering Fieldbook

**Build, evaluate, and hand off an AI-assisted workflow for a manufacturing customer.**

You are embedded with a quality team whose inspection operators spend time finding the correct response to camera blur, dropped frames, and false rejects. Your remit is to clarify the customer’s workflow, prove the system answers from authorized runbooks, design a bounded pilot, and leave the customer with an operable service.

The runnable reference lab uses Python 3.11+, synthetic data, and deterministic retrieval. It requires no third-party packages, cloud account, or model credentials. The later labs ask learners to extend the baseline and defend a deployment decision.

## Start the step-by-step course

Use the [learning roadmap](training/roadmap.md) to plan your milestones. Follow the [eight-session training](training/README.md) from customer discovery through implementation, evaluation, pilot rollout, and handoff. Use the [delivery workbook](training/delivery-workbook.md) to collect the evidence for your capstone.

Use the [Portfolio and Interview Roadmap](training/portfolio-interview-roadmap.md) to turn your capstone into a case study, runnable demo, and interview evidence.

## Run the first lab

From the repository root:

```bash
python -m fde ask --tenant cedar "The inspection image is blurry"
python -m fde ask --tenant cedar "Blurry frames"
python -m fde evaluate
python -m unittest discover -s tests -v
```

On systems where the Python command is `python3`, substitute that command above.

The first query cites Cedar's camera-blur runbook. The second escalates because two runbooks tie. Run the same blur query as Maple to see a different citation. The tenant parameter represents trusted context supplied to the local simulator. In an integrated service, derive that context from the authenticated session before retrieval.

| Policy | Exact decision and citation matches on the supplied fixture |
| --- | ---: |
| Always escalate | 6 / 13 |
| Tenant-scoped keyword retrieval with abstention | 13 / 13 |

These are regression checks on an authored synthetic fixture. They establish expected local behavior for those cases. Use a separate, frozen evaluation set and customer-approved pilot measures to assess generalization and impact.

## Run an end-to-end forward deployment

The [inspection support pilot](projects/inspection-pilot/README.md) takes one customer workflow from discovery and acceptance criteria through shadow evaluation, rollout, rollback, and handoff. Run `python -m fde.pilot` to generate the simulation evidence.

The [customer deployment roadmap](projects/inspection-pilot/deployment-roadmap.md) maps staging, shadow operation, visible pilot, and handoff to decision owners and release evidence.

The [customer case packet](projects/inspection-pilot/customer-case/README.md) adds a changeover scenario, 12 synthetic incident cards, simulated customer acceptance criteria, and an instructor debrief.

The [inspection pilot safety and security guide](projects/inspection-pilot/safety-security.md) covers the read-only OT boundary, tenant access, source approval, and manual fallback. See [SECURITY.md](SECURITY.md) for repository reporting guidance.

The [inspection pilot governance guide](projects/inspection-pilot/governance.md) defines decision owners, review triggers, and a reusable decision record.

The [inspection pilot privacy guide](projects/inspection-pilot/privacy.md) covers data minimization, retention, and review before customer data reaches external services.

## Run the real-image VisA project

The [VisA inspection pilot](projects/visa-inspection/README.md) scores real industrial inspection images and uses measured anomaly review and normal-image review rates to make a release decision.

## Reproduce or extend the evaluation

The [research companion](projects/inspection-pilot/research/README.md) includes reproduction commands, a paired evaluation protocol, and templates for reporting results and release decisions.

## Follow the delivery

| Lab | Work | Evidence to submit |
| --- | --- | --- |
| 1. Discover and scope | Map the operator workflow and agree on pilot outcomes | Discovery brief and acceptance matrix |
| 2. Build a baseline | Run the local system and explain its decisions | Architecture decision record and evaluation report |
| 3. Add a model | Compare a model-backed answerer against the baseline | Held-out comparison and trace examples |
| 4. Integrate and pilot | Design identity, rollout, telemetry, and rollback | Staging checklist and rollback drill |
| 5. Hand off | Run a customer review and transfer ownership | Go/no-go memo, rubric, and runbook |

Start with the [guided labs](docs/labs.md), then use the [pilot packet](docs/pilot.md) and [assessment rubric](docs/assessment.md).

## Request flow

```mermaid
flowchart TD
    A["Tenant context and operator question"] --> B["Filter runbooks by tenant"]
    B --> C["Score eligible runbooks"]
    C --> D{"One positive top match?"}
    D -->|Yes| E["Return excerpt and citation"]
    D -->|No| F["Escalate for human review"]
```

See [CONTRIBUTING.md](CONTRIBUTING.md) to propose a new scenario or improve the evaluation.

## Follow updates

See the [changelog](CHANGELOG.md) for project changes and the [maintainer guide](MAINTAINERS.md) for cohort feedback, release verification, and ongoing ownership.
