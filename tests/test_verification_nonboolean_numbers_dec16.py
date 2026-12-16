"""Boolean telemetry must not pass the independent numeric plan audit."""
from copy import deepcopy
import unittest

from engine.scenario import scenario
from engine.verification import verify_plan

FIELDS = (
    "grid_kw", "solar_used_kw", "charge_kw", "discharge_kw", "base_kw",
    "flexible_kw", "noncritical_shed_kw", "soc_kwh", "grid_limit_kw",
    "solar_available_kw",
)

def minimal_plan(data):
    return {
        "jobs": [],
        "metrics": {},
        "slots": [
            {
                "time": hour,
                "tariff": data["tariff_inr_per_kwh"][index],
                **{field: 0.0 for field in FIELDS},
            }
            for index, hour in enumerate(data["hours"])
        ],
    }

class NonBooleanTelemetryTests(unittest.TestCase):
    def test_boolean_dispatch_values_are_reported_as_non_numeric(self):
        data = scenario()
        plan = minimal_plan(data)
        plan["slots"][0]["grid_kw"] = True
        result = verify_plan(data, plan)
        self.assertFalse(result["passed"])
        self.assertTrue(any("Non-finite hour 0" in issue for issue in result["violations"]))

    def test_boolean_rejection_does_not_mutate_serialized_plan(self):
        data = scenario()
        plan = minimal_plan(data)
        plan["slots"][1]["charge_kw"] = False
        original = deepcopy(plan)
        verify_plan(data, plan)
        self.assertEqual(plan, original)

if __name__ == "__main__":
    unittest.main()