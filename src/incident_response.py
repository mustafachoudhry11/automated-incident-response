"""Safe, local incident-response simulation using synthetic data only."""
from __future__ import annotations

import argparse
import ipaddress
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def load_incident(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        incident = json.load(handle)
    if not isinstance(incident, dict):
        raise ValueError("Incident must be a JSON object")
    return incident


def validate_incident(incident: dict[str, Any]) -> None:
    required = ("incident_id", "title", "severity", "entities")
    missing = [key for key in required if key not in incident]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    if incident["severity"] not in {"Low", "Medium", "High", "Critical"}:
        raise ValueError("Unsupported severity")
    if not isinstance(incident["entities"], dict):
        raise ValueError("entities must be an object")


def enrich_entities(entities: dict[str, Any]) -> dict[str, Any]:
    """Return deterministic lab context; no external lookups are performed."""
    enriched: dict[str, Any] = {}
    raw_ip = entities.get("ip")
    if raw_ip:
        address = ipaddress.ip_address(raw_ip)
        enriched["ip"] = {
            "value": str(address),
            "is_private": address.is_private,
            "lab_indicator": str(address) in {"192.0.2.10", "198.51.100.20"},
            "source": "synthetic-lab-data",
        }
    if entities.get("host"):
        enriched["host"] = {
            "value": str(entities["host"]),
            "asset_context": "Synthetic test endpoint",
            "source": "synthetic-lab-data",
        }
    if entities.get("user"):
        enriched["user"] = {
            "value": str(entities["user"]),
            "identity_context": "Synthetic test identity",
            "source": "synthetic-lab-data",
        }
    return enriched


def process_incident(incident: dict[str, Any], approved: bool = False) -> dict[str, Any]:
    validate_incident(incident)
    enrichment = enrich_entities(incident["entities"])
    response_requested = incident["severity"] in {"High", "Critical"}
    if not response_requested:
        action = "No response action proposed; analyst review according to policy."
        status = "triaged"
    elif approved:
        action = "SIMULATED response approved. No external system was changed."
        status = "simulated_approved"
    else:
        action = "Response held pending explicit human approval."
        status = "approval_required"

    return {
        "incident_id": incident["incident_id"],
        "title": incident["title"],
        "severity": incident["severity"],
        "status": status,
        "enrichment": enrichment,
        "response_action": action,
        "external_actions_performed": False,
        "processed_at": datetime.now(timezone.utc).isoformat(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthetic incident response lab simulator")
    parser.add_argument("--incident", default="samples/incidents/high-severity-sample.json")
    parser.add_argument("--approve", action="store_true", help="Simulate an analyst approval; no real action is taken")
    parser.add_argument("--output", default="output/incident-result.json")
    args = parser.parse_args()

    try:
        result = process_incident(load_incident(Path(args.incident)), approved=args.approve)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"\nResult written to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
