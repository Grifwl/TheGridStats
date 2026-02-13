from datetime import datetime, timedelta
import pytest
from domain.models.statistics import Statistics, StatisticsHistory, StatisticsDifference
from domain.ports.statistics_repository import StatisticsRepository
from application.use_cases.calculate_statistics_difference import CalculateStatisticsDifferenceUseCase


class FakeStatisticsRepository(StatisticsRepository):
    """
    Implementació falsa del port que simula la resposta de la API.
    En lloc de fer una crida real, retorna les dades que li passem.
    """

    def __init__(self, uploads: list[Statistics]):
        self._uploads = uploads

    def get_statistics_between_dates(
        self,
        start_date: datetime,
        end_date: datetime
    ) -> StatisticsHistory:
        return StatisticsHistory(uploads=self._uploads)


@pytest.fixture
def uploads() -> list[Statistics]:
    """Simula les dades que retornaria la API"""
    return [
        Statistics(
            date=datetime.now() - timedelta(days=30),
            stats={'stat_a': 100, 'stat_b': 50}
        ),
        Statistics(
            date=datetime.now() - timedelta(days=15),
            stats={'stat_a': 130, 'stat_b': 50}
        ),
        Statistics(
            date=datetime.now(),
            stats={'stat_a': 180, 'stat_b': 50, 'stat_c': 75}
        ),
    ]


@pytest.fixture
def use_case(uploads) -> CalculateStatisticsDifferenceUseCase:
    repository = FakeStatisticsRepository(uploads=uploads)
    return CalculateStatisticsDifferenceUseCase(statistics_repository=repository)


def test_returns_statistics_difference(use_case):
    result = use_case.execute(
        start_date=datetime.now() - timedelta(days=30),
        end_date=datetime.now()
    )

    assert isinstance(result, StatisticsDifference)


def test_uses_first_and_last_upload(use_case, uploads):
    result = use_case.execute(
        start_date=datetime.now() - timedelta(days=30),
        end_date=datetime.now()
    )

    assert result.initial == uploads[0]
    assert result.final == uploads[-1]


def test_changes_are_correct(use_case):
    result = use_case.execute(
        start_date=datetime.now() - timedelta(days=30),
        end_date=datetime.now()
    )

    changes = result.get_changes()

    assert changes['stat_a'] == 80   # 180 - 100
    assert 'stat_b' not in changes   # Igual, no apareix
    assert changes['stat_c'] == 75   # Clau nova, valor final


def test_raises_when_no_uploads():
    empty_repository = FakeStatisticsRepository(uploads=[])
    use_case = CalculateStatisticsDifferenceUseCase(statistics_repository=empty_repository)

    with pytest.raises(ValueError):
        use_case.execute(
            start_date=datetime.now() - timedelta(days=30),
            end_date=datetime.now()
        )