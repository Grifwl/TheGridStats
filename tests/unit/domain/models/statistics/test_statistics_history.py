from datetime import datetime, timedelta
import pytest
from domain.models.statistics import Statistics, StatisticsHistory


@pytest.fixture(scope="session")
def now() -> datetime:
    """Executed once per test session, shared by all tests"""
    return datetime.now()


@pytest.fixture
def history(now) -> StatisticsHistory:
    """Construeix un StatisticsHistory amb 4 elements desordenats"""
    uploads = [
        Statistics(date=now, stats={'stat_a': 10}),
        Statistics(date=now - timedelta(minutes=5), stats={'stat_a': 10}),
        Statistics(date=now + timedelta(minutes=5), stats={'stat_a': 10}),
        Statistics(date=now + timedelta(minutes=2), stats={'stat_a': 10}),
    ]
    return StatisticsHistory(uploads=uploads)


@pytest.fixture
def first(now) -> Statistics:
    """L'element que hauria de ser el primer (data més antiga)"""
    return Statistics(
        date=now - timedelta(minutes=5),
        stats={'stat_a': 10}
    )


@pytest.fixture
def last(now) -> Statistics:
    """L'element que hauria de ser l'últim (data més nova)"""
    return Statistics(
        date=now + timedelta(minutes=5),
        stats={'stat_a': 10}
    )


def test_get_first_returns_oldest(history, first):
    assert history.get_first() == first


def test_get_last_returns_newest(history, last):
    assert history.get_last() == last


def test_uploads_are_sorted(history):
    dates = [u.date for u in history.uploads]
    assert dates == sorted(dates)


def test_get_first_raises_when_empty():
    empty_history = StatisticsHistory(uploads=[])
    with pytest.raises(ValueError):
        empty_history.get_first()


def test_get_last_raises_when_empty():
    empty_history = StatisticsHistory(uploads=[])
    with pytest.raises(ValueError):
        empty_history.get_last()