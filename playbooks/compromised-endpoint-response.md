# Playbook: Compromised Endpoint Response

## Purpose

Collect endpoint and incident context and coordinate a controlled containment decision.

## Workflow outline

1. Trigger from an eligible Sentinel incident.
2. Extract host entities and validate the device identifier.
3. Retrieve available endpoint details from the approved endpoint-security integration.
4. Correlate device name, user, operating system, risk state and relevant alert context.
5. Present the proposed containment action and operational impact to an authorised approver.
6. If approved, invoke the endpoint platform's supported isolation action.
7. Verify the device state using a separate read operation.
8. Record the approval, action result and verification outcome in the Sentinel incident.
9. If rejected or unsuccessful, route the incident for analyst-led response.

## Safety controls

- Do not isolate a device solely because a host entity appears in an alert.
- Confirm the device identity to reduce the risk of isolating the wrong asset.
- Require explicit approval unless a formally approved policy defines a narrow automatic-containment case.
- Define emergency release and rollback procedures.
- Preserve investigation evidence in accordance with the incident response policy.

## Lab validation

Use a disposable test VM and a test tenant. Verify the approval, rejection, connector failure and release paths. Never test endpoint isolation against a production device without explicit change approval.
