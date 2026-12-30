# Reference Architecture

## Logical components

- **Microsoft Sentinel:** receives security telemetry, runs analytics and creates incidents.
- **Automation rule:** selects eligible incidents and invokes the appropriate playbook.
- **Azure Logic Apps:** orchestrates triage, enrichment, approval and response steps.
- **Enrichment sources:** approved identity, endpoint, threat-intelligence or asset data sources.
- **Response integrations:** approved security controls such as a network blocklist or endpoint management platform.
- **Audit trail:** Sentinel incident comments and Logic Apps run history, subject to retention and access policies.

## High-level flow

```text
Telemetry
   |
   v
Sentinel analytics rule
   |
   v
Sentinel incident
   |
   v
Automation rule
   |
   v
Logic Apps playbook
   |
   +--> Validate incident and severity
   |
   +--> Extract entities
   |
   +--> Enrich identity / host / IP context
   |
   +--> Apply decision and approval gate
   |         |
   |         +--> Rejected / timed out: record and stop
   |         |
   |         +--> Approved: execute permitted response
   |
   v
Record outcome and update incident
```

## Design principles

1. **Least privilege:** use dedicated identities and narrowly scoped permissions.
2. **Human oversight:** require approval for disruptive actions such as IP blocking or endpoint isolation.
3. **Input validation:** validate entity type, format and source before calling an external API.
4. **Resilience:** handle throttling, connector errors, timeouts and partial failures.
5. **Traceability:** record incident ID, action, approver, timestamp and outcome without exposing secrets.
6. **Safe testing:** use synthetic entities and test destinations in a non-production environment.

## Production-readiness considerations

These workflow outlines are not complete deployable solutions. Before production use, define connector authentication, RBAC, network access, data retention, approval ownership, rollback procedures, monitoring and change control.
