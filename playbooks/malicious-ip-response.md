# Playbook: Malicious IP Response

## Purpose

Enrich a suspicious IP address from a Sentinel incident and prepare a controlled network-block action.

## Workflow outline

1. Trigger from an eligible Sentinel incident.
2. Extract IP entities and validate IPv4/IPv6 format.
3. Reject private, loopback, link-local, multicast or otherwise out-of-scope addresses unless the lab explicitly requires them.
4. Enrich the IP using approved threat-intelligence and internal context sources.
5. Check whether the indicator is already present in the target control to avoid duplicate actions.
6. Present the proposed action, indicator, source incident and business impact to an authorised approver.
7. If approved, call the configured network-control integration.
8. Verify the response and record the result in the incident.
9. If rejected, timed out or failed, record the reason and route to an analyst.

## Approval requirements

Blocking an IP can disrupt legitimate users or business partners. Do not execute a block automatically based only on an alert or reputation score. Require an authorised human decision and provide a documented rollback path.

## Lab test data

Use reserved documentation addresses only, such as `192.0.2.10` or `198.51.100.20`. Do not test against public third-party addresses.

## Expected outcomes

- **Approved and successful:** record the control response and verification result.
- **Rejected:** no block is applied; record approver decision.
- **Timed out:** no block is applied; route for manual review.
- **Integration failure:** record a sanitised error and alert the playbook owner.
