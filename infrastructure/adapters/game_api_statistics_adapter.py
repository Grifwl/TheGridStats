import requests as requests_lib
from datetime import datetime
from domain.ports.statistics_repository import StatisticsRepository
from domain.models.statistics import StatisticsHistory
from infrastructure.mappers.api_statistics_mapper import ApiStatisticsMapper


class GameApiStatisticsAdapter(StatisticsRepository):

    def __init__(
        self,
        api_key: str,
        base_url: str,
        mapper: ApiStatisticsMapper,
        requests_client=None
    ):
        self.api_key = api_key
        self.base_url = base_url
        self.mapper = mapper
        self.requests_client = requests_client or requests_lib

    def get_statistics_between_dates(
        self,
        start_date: datetime,
        end_date: datetime
    ) -> StatisticsHistory:
        response = self.requests_client.get(
            self.base_url,
            params={
                'key': self.api_key,
                't0': int(start_date.timestamp()),
                't1': int(end_date.timestamp())
            },
            timeout=10
        )
        response.raise_for_status()

        return self.mapper.to_statistics_history(response.json())