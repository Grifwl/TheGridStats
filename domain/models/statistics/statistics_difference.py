from dataclasses import dataclass
from typing import Dict
from domain.models.statistics.statistics import Statistics


@dataclass
class StatisticsDifference:
    initial: Statistics
    final: Statistics

    def get_changes(self) -> Dict[str, int]:
        """
        Returns the statistics that have changed.

        Rules:
        - If the value is the same, it is not included
        - If the key is new in the final upload, the final value is included
        - If the final value is greater, the difference is included
        """
        changes = {}

        for key, final_value in self.final.stats.items():
            initial_value = self.initial.get_stat(key, default=0)

            if final_value > initial_value:
                changes[key] = final_value - initial_value

        return changes