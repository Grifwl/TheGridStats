from datetime import datetime, timedelta
import pytest
from domain.models.statistics import Statistics, StatisticsDifference


@pytest.fixture
def initial() -> Statistics:
    return Statistics(
        date=datetime.now() - timedelta(days=30),
        stats={
            'stat_a': 100,
            'stat_b': 50,
            'stat_c': 200,
        }
    )


@pytest.fixture
def final() -> Statistics:
    return Statistics(
        date=datetime.now(),
        stats={
            'stat_a': 150,   # Ha augmentat
            'stat_b': 50,    # Igual
            'stat_c': 200,   # Igual
            'stat_d': 75,    # Clau nova
        }
    )


@pytest.fixture
def difference(initial, final) -> StatisticsDifference:
    return StatisticsDifference(initial=initial, final=final)


def test_increased_stat_shows_difference(difference):
    changes = difference.get_changes()
    assert changes['stat_a'] == 50  # 150 - 100


def test_equal_stat_not_shown(difference):
    changes = difference.get_changes()
    assert 'stat_b' not in changes
    assert 'stat_c' not in changes


def test_new_key_shows_final_value(difference):
    changes = difference.get_changes()
    assert changes['stat_d'] == 75


def test_no_changes_returns_empty():
    initial = Statistics(
        date=datetime.now() - timedelta(days=30),
        stats={'stat_a': 100}
    )
    final = Statistics(
        date=datetime.now(),
        stats={'stat_a': 100}
    )
    diff = StatisticsDifference(initial=initial, final=final)

    assert diff.get_changes() == {}


def test_only_final_keys_are_considered():
    initial = Statistics(
        date=datetime.now() - timedelta(days=30),
        stats={'stat_a': 100, 'old_stat': 999}
    )
    final = Statistics(
        date=datetime.now(),
        stats={'stat_a': 150}
    )
    diff = StatisticsDifference(initial=initial, final=final)

    changes = diff.get_changes()

    assert 'old_stat' not in changes