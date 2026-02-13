from abc import ABC, abstractmethod
from datetime import datetime
from domain.models.statistics import StatisticsHistory


class StatisticsRepository(ABC):

    @abstractmethod
    def get_statistics_between_dates(
        self,
        start_date: datetime,
        end_date: datetime
    ) -> StatisticsHistory:
        pass