import unittest

from src.incident_response import process_incident, validate_incident


BASE = {
    "incident_id": "LAB-INC-001",
    "title": "Multiple failed sign-ins followed by a successful sign-in",
    "severity": "High",
    "entities": {
        "ip": "192.0.2.10",
        "host": "LAB-WIN11-01",
        "user": "analyst@example.test"
    }
}


class IncidentResponseTests(unittest.TestCase):
    def test_high_severity_requires_approval_by_default(self):
        result = process_incident(BASE)
        self.assertEqual(result["status"], "approval_required")
        self.assertFalse(result["external_actions_performed"])

    def test_approval_is_simulated_only(self):
        result = process_incident(BASE, approved=True)
        self.assertEqual(result["status"], "simulated_approved")
        self.assertFalse(result["external_actions_performed"])

    def test_synthetic_entities_are_enriched(self):
        result = process_incident(BASE)
        self.assertEqual(result["enrichment"]["host"]["value"], "LAB-WIN11-01")
        self.assertTrue(result["enrichment"]["ip"]["lab_indicator"])

    def test_invalid_ip_is_rejected(self):
        incident = {**BASE, "entities": {"ip": "not-an-ip"}}
        with self.assertRaises(ValueError):
            process_incident(incident)

    def test_missing_fields_are_rejected(self):
        with self.assertRaises(ValueError):
            validate_incident({"incident_id": "LAB-INC-002"})


if __name__ == "__main__":
    unittest.main()
