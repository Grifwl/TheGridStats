from datetime import datetime, timezone
import pytest
from domain.models.statistics import Statistics, StatisticsHistory
from infrastructure.mappers.api_statistics_mapper import ApiStatisticsMapper


@pytest.fixture
def api_response() -> list:
    """Simula la resposta real de la API"""
    return [
        {
            "id": 7612887,
            "timestamp": 1739314499,
            "stats": {
                "ap": 12442732,
                "lifetime_ap": 138538821,
                "hacks": 74349,
            }
        },
        {
            "id": 7614708,
            "timestamp": 1739428218,
            "stats": {
                "ap": 12452381,
                "lifetime_ap": 138548470,
                "hacks": 74365,
            }
        }
    ]


@pytest.fixture
def mapper() -> ApiStatisticsMapper:
    return ApiStatisticsMapper()


def test_maps_single_upload_to_statistics(mapper, api_response):
    result = mapper.to_statistics(api_response[0])

    assert isinstance(result, Statistics)


def test_maps_timestamp_to_datetime(mapper, api_response):
    result = mapper.to_statistics(api_response[0])

    expected_date = datetime.fromtimestamp(1739314499, tz=timezone.utc)
    assert result.date == expected_date


def test_maps_stats_dict(mapper, api_response):
    result = mapper.to_statistics(api_response[0])

    assert result.stats['ap'] == 12442732
    assert result.stats['lifetime_ap'] == 138538821
    assert result.stats['hacks'] == 74349


def test_maps_list_to_statistics_history(mapper, api_response):
    result = mapper.to_statistics_history(api_response)

    assert isinstance(result, StatisticsHistory)
    assert len(result.uploads) == 2


def test_statistics_history_is_sorted_by_date(mapper, api_response):
    # Invertim l'ordre per comprovar que s'ordena
    reversed_response = list(reversed(api_response))
    result = mapper.to_statistics_history(reversed_response)

    assert result.uploads[0].date < result.uploads[1].date