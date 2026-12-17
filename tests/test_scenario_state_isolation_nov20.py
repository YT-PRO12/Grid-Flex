"""A scenario call must never mutate module defaults or another result."""
from copy import deepcopy
import unittest

from engine.scenario import DEFAULT, scenario


class ScenarioStateIsolationTests(unittest.TestCase):
    def test_nested_mutations_do_not_leak_between_scenario_calls(self):
        original = deepcopy(DEFAULT)
        first = scenario()
        first["battery"]["capacity_kwh"] = -999
        first["jobs"][0]["power_kw"] = -1
        first["solar_kw"].clear()

        second = scenario()
        self.assertEqual(second["battery"]["capacity_kwh"], 72)
        self.assertEqual(second["jobs"][0]["power_kw"], 29)
        self.assertEqual(len(second["solar_kw"]), 12)
        self.assertEqual(DEFAULT, original)

    def test_independent_calls_return_independent_nested_collections(self):
        first = scenario(preset="normal")
        second = scenario(preset="normal")
        first["jobs"][0]["name"] = "mutated fixture"
        first["hours"][0] = "00:00"
        self.assertEqual(second["jobs"][0]["name"], "CNC milling")
        self.assertEqual(second["hours"][0], "08:00")

if __name__ == "__main__":
    unittest.main()