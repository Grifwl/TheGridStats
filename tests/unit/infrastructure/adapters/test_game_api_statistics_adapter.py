from datetime import datetime, timezone
from unittest.mock import MagicMock
import pytest
from domain.models.statistics import StatisticsHistory, Statistics
from infrastructure.adapters.game_api_statistics_adapter import GameApiStatisticsAdapter
from infrastructure.mappers.api_statistics_mapper import ApiStatisticsMapper


@pytest.fixture
def api_response() -> list:
    """Simula la resposta real de la API"""
    return [
        {
            "id": 8220140,
            "timestamp": 1770851859,
            "stats": {"ap": 51593775, "hacks": 87916}
        },
        {
            "id": 8221783,
            "timestamp": 1770965550,
            "stats": {"ap": 51609381, "hacks": 87930}
        }
    ]


@pytest.fixture
def mock_requests(api_response):
    """Simula la crida HTTP sense fer-la realment"""
    mock = MagicMock()
    mock.get.return_value.json.return_value = api_response
    mock.get.return_value.raise_for_status = MagicMock()
    return mock


@pytest.fixture
def adapter(mock_requests) -> GameApiStatisticsAdapter:
    return GameApiStatisticsAdapter(
        api_key="fake-api-key",
        base_url="https://the-grid.org/r/export/",
        mapper=ApiStatisticsMapper(),
        requests_client=mock_requests
    )


def test_returns_statistics_history(adapter):
    result = adapter.get_statistics_between_dates(
        start_date=datetime(2026, 2, 11, tzinfo=timezone.utc),
        end_date=datetime(2026, 2, 13, tzinfo=timezone.utc)
    )

    assert isinstance(result, StatisticsHistory)


def test_calls_api_with_correct_params(adapter, mock_requests):
    start = datetime(2026, 2, 11, tzinfo=timezone.utc)
    end = datetime(2026, 2, 13, tzinfo=timezone.utc)

    adapter.get_statistics_between_dates(start_date=start, end_date=end)

    mock_requests.get.assert_called_once_with(
        "https://the-grid.org/r/export/",
        params={
            'key': 'fake-api-key',
            't0': int(start.timestamp()),
            't1': int(end.timestamp())
        },
        timeout=10
    )


def test_returns_correct_number_of_uploads(adapter):
    result = adapter.get_statistics_between_dates(
        start_date=datetime(2026, 2, 11, tzinfo=timezone.utc),
        end_date=datetime(2026, 2, 13, tzinfo=timezone.utc)
    )

    assert len(result.uploads) == 2