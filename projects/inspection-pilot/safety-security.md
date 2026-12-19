# Safety and security · Inspection Support Pilot

The inspection assistant proposes read-only guidance from approved runbooks. Quality retains lot-disposition authority. Inspection engineering uses the customer's change approval process for settings. The application should have no write path to cameras, inspection recipes, PLCs, line controls, or safety interlocks. Existing plant procedures remain the source of emergency actions. The assistant's rollback disables suggestions and restores manual triage.

## Boundaries and evidence

| Concern | Required behavior | Evidence for the gate |
| --- | --- | --- |
| Operational safety | Request missing evidence and route ambiguous or unapproved situations to a human. Use approved procedures and preserve operator authority. | Review the missing-lot-reference case with Quality. Confirm that no lot release or settings change is proposed as an authorized action. |
| Tenant access | Resolve identity and tenant on the service side. Filter eligible sources before retrieval. Reject unknown identity and verify that returned citations belong to permitted sources. | Use two authorized staging accounts and approved synthetic records to verify their allow and deny outcomes. |
| Source integrity | Track document owner, approval status, and revision. Escalate if evidence is unavailable, stale, or contradictory. If a model is added, treat ticket and document text as data and validate its structured output and citations. | Link source approval records and compare reviewed decisions for the stale and conflicting runbook cards. |
| Data protection | Keep teaching artifacts synthetic. For a customer pilot, agree on permitted data, retention, and who can see images, traces, and logs. Use minimal ticket metadata and restrict access to evidence. | Review the staging data inventory, access list, and sample audit records with the owner. |
| Service recovery | Preserve the manual queue during shadow mode and verify that it receives work after suggestions are disabled. Escalate suspected unauthorized disclosure to the customer’s security contact and notify Quality of disputed guidance. | Record the owner, elapsed time, and confirmation of manual receipt from a witnessed staging drill. |
| Change control | Review source and dependency changes and verify the revision before deployment. Keep privileged credentials out of the repository and grant each integration only the access it needs. | Review the proposed revision, CI result, and staging permissions with the service owner. |

For context, see [NIST SP 800-82 Rev. 3, Guide to Operational Technology Security](https://doi.org/10.6028/NIST.SP.800-82r3) and the [NIST Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1) for model-backed extensions.

## Learner exercise

1. Run `python -m fde pilot` from the repository root. Locate `matching_tenant_citations`, `unknown_operator_rejected`, and `rollback_routes_to_humans_without_citations`.
2. Review [incident cards IC01, IC06, IC07, and IC08](customer-case/incident-cards.md). For each, record the expected disposition, evidence, and receiving owner. Compare your reasoning with the [instructor key](customer-case/instructor-key.md).
3. For each concern in the table, record observed evidence or mark it pending. The replay uses simulated identities and routes. Authentication, live queue integration, source approval, data handling, and OT isolation require separate staging evidence.
4. Present the record at the [deployment gate review](deployment-roadmap.md). Hold the pilot when evidence for the applicable controls is missing. For a confirmed boundary failure, disable suggestions and confirm manual receipt before proposing re-entry.

Use the [repository reporting guidance](../../SECURITY.md) for security concerns about the Fieldbook itself.
