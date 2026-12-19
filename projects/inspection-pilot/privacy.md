# Privacy by design · Inspection Support Pilot

The fieldbook uses synthetic tickets and identities. The baseline runs locally. The pilot evidence records ticket identifiers, tenant, decisions, citation identifiers, and routes. It omits raw questions and images. In a real deployment, even identifiers and timestamps can become personal data when linked to other records. Review those linkages and the purpose of each processing step before collecting customer data.

## Data inventory and handling

| Data | Purpose in a customer pilot | Proposed handling |
| --- | --- | --- |
| Inspection image | Verify a reported visual defect | Keep the original in approved storage. Share an access-controlled reference by default. When a crop is needed, include the minimum region and review for people, badges, readable serials, and unnecessary metadata. |
| Ticket text, station, lot, and time window | Identify the incident and route it | Collect only the fields needed for triage. Keep raw questions out of routine telemetry. Review whether station and shift fields can identify someone when combined. |
| Operator identity | Resolve role and tenant for access | Derive identity from the trusted session. Keep direct identifiers in the approved identity system and use scoped identifiers in analytics where practical. |
| Citation and routing trace | Verify support, review decisions, and recover from incidents | Use a correlation ID, decision, citation revision, route, and timestamp where needed. Limit trace access and verify destination-specific redaction. |
| Course and research artifacts | Reproduce the exercise and evaluate a candidate | Publish synthetic scenarios. Route proposed research involving employees or identifiable records through the applicable institutional and customer review process before collection. |

## Customer pilot review

1. **Define the purpose and owner.** Document why each data field is necessary, who owns it, where it flows, and who may access it. Review with the customer data owner and privacy lead. Agree on operator-facing communication and a contact for privacy questions.
2. **Verify collection and access.** Use synthetic staging records to inspect what reaches the assistant, queue, logs, and analytics. Validate that tenant access boundaries also apply to image references, exports, and review tools.
3. **Review external processing.** Before sending any customer data to a model provider, confirm approval, permitted data fields, processing location, retention, reuse or training terms, and authorized subprocessors. Include provider logs and support tooling in the review. Keep processing on the approved path while those questions are open.
4. **Define retention and deletion.** Set a purpose-based period for each record category with the data owner. Record the deletion owner and verify deletion or expiry in primary storage, exported datasets, and backups according to the approved schedule and applicable holds.
5. **Confirm response and review.** Route possible privacy incidents to the designated customer owner. Record the affected destinations and decisions, preserve evidence through the approved process, and review the data flow again when a provider, field, recipient, or intended use changes.

## Exercise · An image shows more than the label

A false-reject ticket includes a wide inspection image with a worker badge in frame. Ask the learner to identify what data is needed to triage the issue, what could be omitted from the assistant request, and who can authorize a separate review of the original.

**Expected decision:** Keep the original in approved storage, restrict its reference to authorized reviewers, and use an approved minimum crop or a synthetic substitute for the exercise. Check that routine traces contain neither the image nor raw question text. If the image had already reached an unapproved destination, follow the customer's privacy incident route.

Record the evidence and its limits in the [governance decision record](governance.md). Use the [safety and security guide](safety-security.md) for operational controls and the [deployment roadmap](deployment-roadmap.md) for gate ownership. The [NIST Privacy Framework](https://www.nist.gov/privacy-framework) provides background for identifying data processing, governance, individual communication, and protection.
