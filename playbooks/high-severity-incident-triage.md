# Playbook: High-Severity Incident Triage

## Purpose

Collect a consistent set of incident details and enrichment context when a high-severity Microsoft Sentinel incident is created.

## Trigger

A Sentinel automation rule invokes the Logic Apps playbook for an eligible high-severity incident.

## Workflow outline

1. Receive the Sentinel incident payload.
2. Validate that the incident ID and severity are present.
3. Retrieve incident title, description, status, tactics and timestamps.
4. Extract available entities, such as accounts, hosts and IP addresses.
5. Enrich entities using approved data sources.
6. Build a concise triage summary with references to supporting records.
7. Add the summary to the incident or route it to the designated analyst queue.
8. Record success or failure for each enrichment step.

## Decision points

- If the incident payload is incomplete, stop enrichment and record the validation failure.
- If an enrichment connector fails, continue with available context and mark the missing source.
- If the incident is already closed, follow organisational policy on whether processing should stop.

## Example triage summary

```text
Incident: <incident-id>
Severity: High
Entities: <validated entity summary>
Enrichment: <completed / partial / failed>
Recommended next step: Analyst review
Automation outcome: <success / partial / failed>
```

## Safety

This playbook is read-oriented. It must not isolate endpoints, block IPs, disable accounts or perform other disruptive actions.
