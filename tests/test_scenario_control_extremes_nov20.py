"""Scenario controls accept their declared finite lower and upper bounds."""
import unittest

from engine.scenario import scenario


class ScenarioControlExtremeTests(unittest.TestCase):
    def test_lower_and_upper_control_values_are_applied_exactly(self):
        result = scenario(
            preset="normal", solar_scale=0.25, tariff_multiplier=2.0,
            demand_scale=0.75, battery_capacity=36, initial_soc=8,
            evening_grid_cap=60, carbon_price=15, battery_wear_cost=20,
        )
        self.assertEqual(result["solar_kw"][0], 2.0)
        self.assertEqual(result["base_kw"][0], 24.0)
        self.assertEqual(result["tariff_inr_per_kwh"][0], 14.0)
        self.assertEqual(result["battery"]["capacity_kwh"], 36)
        self.assertEqual(result["battery"]["initial_kwh"], 8)
        self.assertEqual(result["controls"]["carbon_price"], 15)
        self.assertEqual(result["controls"]["battery_wear_cost"], 20)

if __name__ == "__main__":
    unittest.main()