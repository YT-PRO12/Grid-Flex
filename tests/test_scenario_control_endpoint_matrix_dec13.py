"""The full documented operating envelope is inclusive and deterministic."""
import pytest

from engine.scenario import scenario


@pytest.mark.parametrize("controls", [
    {"solar_scale": 0.25, "tariff_multiplier": 0.5, "carbon_price": 0,
     "demand_scale": 0.75, "battery_capacity": 36, "evening_grid_cap": 60,
     "battery_wear_cost": 0},
    {"solar_scale": 1.5, "tariff_multiplier": 2.0, "carbon_price": 15,
     "demand_scale": 1.35, "battery_capacity": 120, "evening_grid_cap": 165,
     "battery_wear_cost": 20},
])
def test_control_range_endpoints_are_accepted(controls):
    result = scenario(**controls)
    assert result["controls"]["solar_scale"] == controls["solar_scale"]
    assert result["battery"]["capacity_kwh"] == controls["battery_capacity"]


@pytest.mark.parametrize("field,value", [
    ("solar_scale", 0.249), ("solar_scale", 1.501),
    ("tariff_multiplier", 0.499), ("tariff_multiplier", 2.001),
    ("carbon_price", -0.001), ("carbon_price", 15.001),
    ("demand_scale", 0.749), ("demand_scale", 1.351),
    ("battery_capacity", 35.99), ("battery_capacity", 120.01),
    ("evening_grid_cap", 59.99), ("evening_grid_cap", 165.01),
])
def test_control_values_outside_range_are_rejected(field, value):
    with pytest.raises(ValueError, match=field):
        scenario(**{field: value})
