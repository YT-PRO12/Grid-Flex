"""Scenario controls should scale only their intended synthetic series."""
from copy import deepcopy
from engine.scenario import DEFAULT, scenario

def test_scaling_controls_are_applied_to_their_own_series():
    baseline=deepcopy(DEFAULT)
    result=scenario(solar_scale=1.2,demand_scale=1.1,tariff_multiplier=1.5)
    assert result["solar_kw"]==[round(value*1.2,2) for value in baseline["solar_kw"]]
    assert result["base_kw"]==[round(value*1.1,2) for value in baseline["base_kw"]]
    assert result["tariff_inr_per_kwh"]==[round(value*1.5,2) for value in baseline["tariff_inr_per_kwh"]]
    assert DEFAULT==baseline

def test_production_surge_records_requested_and_effective_demand_scale():
    result=scenario(preset="production-surge",demand_scale=1.05)
    assert result["controls"]["requested_demand_scale"]==1.05
    assert result["controls"]["demand_scale"]==round(1.05*1.16,4)
    assert result["base_kw"][0]==round(DEFAULT["base_kw"][0]*1.05*1.16,2)