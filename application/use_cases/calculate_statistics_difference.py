from datetime import datetime
from domain.ports.statistics_repository import StatisticsRepository
from domain.models.statistics import StatisticsDifference


class CalculateStatisticsDifferenceUseCase:

    def __init__(self, statistics_repository: StatisticsRepository):
        self.statistics_repository = statistics_repository

    def execute(self, start_date: datetime, end_date: datetime) -> StatisticsDifference:
        history = self.statistics_repository.get_statistics_between_dates(
            start_date,
            end_date
        )

        return StatisticsDifference(
            initial=history.get_first(),
            final=history.get_last()
        )