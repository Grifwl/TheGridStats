from dataclasses import dataclass
from datetime import datetime
from typing import Dict


@dataclass
class Statistics:
    date: datetime
    stats: Dict[str, int]

    def get_stat(self, key: str, default: int = 0) -> int:
        return self.stats.get(key, default)
