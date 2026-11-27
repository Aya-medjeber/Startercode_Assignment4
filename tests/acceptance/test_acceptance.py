"""Automated acceptance tests: every Scenario in features/*.feature becomes a pytest test."""
from pathlib import Path
from types import SimpleNamespace

import pytest

from drivers.booking_driver import BookingDriver
from tests.acceptance import steps  # noqa: F401  (registers step definitions)
from tests.acceptance.gherkin import parse_feature, run_scenario

FEATURE_DIR = Path(__file__).parent / 'features'
SCENARIOS = [sc for f in sorted(FEATURE_DIR.glob('*.feature')) for sc in parse_feature(f)]


def test_minimum_scenario_coverage():
    """Assignment requires >= 5 scenarios, >= 2 successful, >= 3 failure."""
    success = [s for s in SCENARIOS if any('is successful' in st.text for st in s.steps)]
    failure = [s for s in SCENARIOS if any('is rejected' in st.text for st in s.steps)]
    assert len(SCENARIOS) >= 5
    assert len(success) >= 2
    assert len(failure) >= 3


@pytest.mark.parametrize('scenario', SCENARIOS, ids=[s.name for s in SCENARIOS])
def test_scenario(scenario):
    context = SimpleNamespace(driver=BookingDriver())
    run_scenario(scenario, context)
