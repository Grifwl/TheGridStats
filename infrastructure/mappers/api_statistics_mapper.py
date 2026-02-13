from datetime import datetime, timezone
from domain.models.statistics import Statistics, StatisticsHistory


class ApiStatisticsMapper:

    def to_statistics(self, upload: dict) -> Statistics:
        return Statistics(
            date=datetime.fromtimestamp(upload["timestamp"], tz=timezone.utc),
            stats=upload["stats"]
        )

    def to_statistics_history(self, api_response: list) -> StatisticsHistory:
        uploads = [
            self.to_statistics(upload)
            for upload in api_response
        ]
        return StatisticsHistory(uploads=uploads)
