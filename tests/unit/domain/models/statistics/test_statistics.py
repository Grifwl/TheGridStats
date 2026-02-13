from datetime import datetime
import pytest
from domain.models.statistics import Statistics


@pytest.fixture
def statistic() -> Statistics:
    return Statistics(
        date=datetime.now(),
        stats={'stat_a': 10}
    )


def test_get_existing_stat(statistic):
    assert statistic.get_stat('stat_a') == 10


def test_get_missing_stat_returns_zero(statistic):
    assert statistic.get_stat('stat_b') == 0


def test_get_missing_stat_returns_custom_default(statistic):
    assert statistic.get_stat('stat_b', default=99) == 99