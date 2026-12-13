"""Outage windows and requested/effective controls remain auditable."""
from copy import deepcopy

from engine.scenario import DEFAULT, scenario


def test_emergency_outage_marks_only_the_declared_two_hour_window():
    result = scenario("emergency-outage")
    assert result["emergency"] is True
    assert result["max_sheddable_share"] == 0.30
    assert result["grid_limit_kw"][8:10] == [0, 0]
    assert result["outage_hours"] == [result["hours"][8], result["hours"][9]]
    assert all(value > 0 for value in result["grid_limit_kw"][:8])
    assert all(value > 0 for value in result["grid_limit_kw"][10:])


def test_production_surge_records_requested_and_effective_scale_without_mutation():
    before = deepcopy(DEFAULT)
    result = scenario("production-surge", demand_scale=1.0)
    assert result["controls"]["requested_demand_scale"] == 1.0
    assert result["controls"]["demand_scale"] == 1.16
    assert result["base_kw"][0] == round(DEFAULT["base_kw"][0] * 1.16, 2)
    assert DEFAULT == before
