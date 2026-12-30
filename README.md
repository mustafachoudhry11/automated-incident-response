# Automated Incident Response

A safe, lab-focused portfolio project demonstrating incident triage, entity enrichment, approval handling and audit-friendly outcomes. The repository includes a runnable Python simulator and automated GitHub Actions tests.

## What this project demonstrates

- High-severity incident intake and validation.
- Synthetic IP, host and user enrichment.
- Approval-required handling for high/critical incidents.
- Explicit separation between a simulated response and a real security action.
- Unit testing and continuous integration.

## Run without Azure

You do not need an Azure subscription or any external service to understand the workflow. The simulator uses Python's standard library and synthetic data.

If Python is available in your environment, run:

```bash
python src/incident_response.py
```

The default sample incident is high severity, so the result will be held pending approval. To simulate an analyst approval (still no external action):

```bash
python src/incident_response.py --approve
```

To select another incident or output file:

```bash
python src/incident_response.py --incident samples/incidents/high-severity-sample.json --output output/result.json
```

The result is written to the `output/` directory, which is intentionally excluded from version control.

## Project structure

```text
src/
  incident_response.py
tests/
  test_incident_response.py
samples/
  incidents/
    high-severity-sample.json
  workflow-outline.json
playbooks/
  high-severity-incident-triage.md
  malicious-ip-response.md
  compromised-endpoint-response.md
docs/
  architecture.md
.github/workflows/
  tests.yml
```

## Automated testing

GitHub Actions runs unit tests and executes the simulator when relevant source, test or sample files change. Tests cover approval handling, synthetic enrichment, invalid IP input and required incident fields.

## Safety boundaries

- All incident identities and indicators are synthetic.
- The sample IP belongs to a documentation-only address range.
- No network calls, account changes, endpoint isolation or firewall updates are performed.
- The approval flag only changes the simulated outcome.
- This project is not connected to Microsoft Sentinel, Azure Logic Apps, Defender or Cloudflare.
- Do not add employer/client telemetry, secrets, access tokens or production configuration.

## Interactive dashboard

An interactive, browser-based incident dashboard is available in [`index.html`](index.html). It shows synthetic incidents, severity metrics, entity context, simulated approval/rejection decisions and an audit activity panel. It uses no external libraries and makes no network calls.

To publish it with GitHub Pages, open **Settings → Pages**, choose **Deploy from a branch**, select **main** and **/(root)**, then save. GitHub will provide the Pages URL when deployment is ready. The dashboard can also be previewed locally by opening `index.html` in a browser after downloading the repository.

## Architecture and playbooks

- [Reference architecture](docs/architecture.md)
- [High-severity triage](playbooks/high-severity-incident-triage.md)
- [Malicious IP response](playbooks/malicious-ip-response.md)
- [Compromised endpoint response](playbooks/compromised-endpoint-response.md)
- [Illustrative workflow outline](samples/workflow-outline.json)

## Next development stages

1. Add structured audit events and scenario-specific outcomes.
2. Add more synthetic incident scenarios and test cases.
3. Add a simple web interface for demonstration.
4. Document how the lab workflow maps to Sentinel automation rules and Logic Apps connectors.

## Disclaimer

This is an educational portfolio project for authorised learning and demonstration. It is not a production incident-response platform and does not perform real containment or remediation.
