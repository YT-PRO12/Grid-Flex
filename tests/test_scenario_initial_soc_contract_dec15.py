"""Battery state-of-charge controls are bounded by usable scenario capacity."""
import pytest
from engine.scenario import scenario

@pytest.mark.parametrize("capacity,soc",[(36,8),(36,36),(72,8),(72,72),(120,120)])
def test_initial_soc_inclusive_bounds(capacity,soc):
    result=scenario(battery_capacity=capacity,initial_soc=soc)
    assert result["battery"]["capacity_kwh"]==capacity
    assert result["battery"]["initial_kwh"]==soc

@pytest.mark.parametrize("capacity,soc",[(36,7.99),(36,36.01),(72,7),(72,72.01),(120,121)])
def test_initial_soc_outside_capacity_is_rejected(capacity,soc):
    with pytest.raises(ValueError,match="initial_soc"): scenario(battery_capacity=capacity,initial_soc=soc)

def test_battery_limited_preset_caps_capacity_before_soc_validation():
    with pytest.raises(ValueError,match="initial_soc"): scenario(preset="battery-limited",battery_capacity=72,initial_soc=50)
    result=scenario(preset="battery-limited",battery_capacity=72,initial_soc=40)
    assert result["battery"]["capacity_kwh"]==40