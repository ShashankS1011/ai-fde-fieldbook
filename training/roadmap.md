# AI Forward Deployed Engineering learning roadmap

Use this roadmap to plan your progress through the [eight-session course](README.md). Each stage builds toward the same outcome: deliver the inspection support workflow and defend a pilot decision with evidence.

## Before you start

Budget one session per week for an eight-week pace, or two sessions per week for a four-week pace. Allow 60–120 minutes per session plus capstone preparation. Bring basic Python and Git skills. The core training uses synthetic data and runs locally with Python 3.11+.

If your time is limited, first reproduce the baseline and pilot using Sessions 3 and 6. Then return to the full sequence to connect the technical results to customer acceptance, integration, and handoff.

## Milestones

| Stage | Sessions | What you should be able to demonstrate | Evidence to carry forward |
| --- | --- | --- | --- |
| Scope the engagement | [1. Discovery](README.md#session-1--discover-the-customer-workflow) · [2. Acceptance](README.md#session-2--write-a-measurable-acceptance-plan) | Explain the current workflow, identify the customer owner, and agree on observable release criteria | Discovery brief and acceptance matrix |
| Build and evaluate | [3. Vertical slice](README.md#session-3--run-and-extend-the-vertical-slice) · [4. Evaluation](README.md#session-4--evaluate-before-proposing-a-change) | Reproduce cited answers and escalations, then compare policies on the same held-out requests | Verified runbook change, frozen case set, and paired results |
| Integrate and pilot | [5. Integration](README.md#session-5--design-the-customer-integration) · [6. Pilot](README.md#session-6--run-shadow-pilot-and-rollback) | Define how identity and routing work, demonstrate shadow and pilot behavior, and verify manual fallback | Interface contract, staging checklist, and pilot evidence JSON |
| Operate and hand off | [7. Operations](README.md#session-7--prepare-operations-and-handoff) · [8. Capstone](README.md#session-8--present-the-capstone-and-transfer-ownership) | Rehearse an incident, transfer ownership, and defend a go, conditional go, or no-go decision | Operating runbook, handoff record, demo, and decision memo |

Carry your artifacts forward in the [delivery workbook](delivery-workbook.md). Review each stage with a peer playing the customer or receiving engineer. If the peer cannot verify the evidence, record the missing item and close it before relying on that result in the capstone.

Use the [customer deployment roadmap](../projects/inspection-pilot/deployment-roadmap.md) during the integration and pilot sessions to distinguish learner milestones from customer release decisions.

## Choose an extension after the capstone

| Path | Next project | Evidence of completion |
| --- | --- | --- |
| Applied AI engineering | Add a model-backed answerer and compare it with the deterministic reference | Frozen comparison with per-case citations, unsupported answers, and review workload |
| Deployment and operations | Connect a mock identity provider and ticket queue in staging | Integration checks, timed rollback, and a handoff a second engineer can execute |
| Portfolio and interview | Build a public case study and rehearse a customer-facing demo | [Portfolio and Interview Roadmap](portfolio-interview-roadmap.md) |
| Research | Extend the synthetic study with independent annotation and a prespecified paired analysis | Versioned protocol, case-level results, and an explicit account of limits on generalization |

The [inspection pilot](../projects/inspection-pilot/README.md) is the shared case. Use the [research companion](../projects/inspection-pilot/research/README.md) for study templates and the [capstone rubric](../docs/assessment.md) to review the final evidence packet.
