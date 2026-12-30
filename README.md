# Automated Incident Response

A lab-focused portfolio demonstrating how Microsoft Sentinel and Azure Logic Apps can support security incident triage, enrichment and controlled response.

## Objectives

- Standardise initial triage for high-severity Sentinel incidents.
- Enrich alerts with identity, host and indicator context.
- Demonstrate a malicious-IP response workflow with an approval gate.
- Demonstrate a compromised-endpoint response workflow with analyst authorisation.
- Record actions and outcomes for investigation and auditability.

## Reference architecture

1. Microsoft Sentinel analytics rules generate incidents.
2. Sentinel automation rules invoke an Azure Logic Apps playbook.
3. The playbook validates the incident and extracts relevant entities.
4. Enrichment actions gather context from approved sources.
5. Approval steps determine whether a response action is permitted.
6. The playbook records the result and updates the incident.

See [Architecture](docs/architecture.md).

## Playbooks

| Playbook | Purpose | Safety control |
|---|---|---|
| [High-severity incident triage](playbooks/high-severity-incident-triage.md) | Collect incident metadata and prioritise investigation | No disruptive action |
| [Malicious IP response](playbooks/malicious-ip-response.md) | Enrich an IP and prepare a block action | Human approval before blocking |
| [Compromised endpoint response](playbooks/compromised-endpoint-response.md) | Enrich host context and prepare containment | Human approval before isolation |

See [sample workflow outline](samples/workflow-outline.json).

## Security and implementation notes

- These are generic lab examples, not production configurations.
- Replace placeholder connectors, resource IDs, table names and parameters in an authorised test environment.
- Validate permissions and API scopes using least privilege.
- Require approval for actions that can disrupt access or business services.
- Add idempotency checks, error handling, retries, timeouts and audit logging before production use.
- Never commit real tokens, secrets, customer data, employer telemetry or internal configuration.

## Suggested lab validation

1. Generate a test Sentinel incident using synthetic data.
2. Confirm the playbook receives the expected incident payload.
3. Validate entity extraction and enrichment outputs.
4. Test approval, rejection, timeout and connector-failure paths.
5. Confirm no blocking or endpoint isolation occurs without explicit approval.
6. Capture sanitised execution evidence and document limitations.

## Disclaimer

All examples are educational and intended for authorised lab environments. They do not represent the production environment or confidential procedures of any employer or client.
