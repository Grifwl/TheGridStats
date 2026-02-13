from dataclasses import dataclass

from domain.models.statistics import Statistics


@dataclass
class StatisticsHistory:
    uploads: list[Statistics]

    def __post_init__(self):
        """ S'ha d'assegurar que la llista uploads està ordenada. """
        self.uploads = sorted(self.uploads, key=lambda h: h.date)

    def append(self, statistics: Statistics) -> None:
        """
        Adds an element to the list, then sorts it by the date in the element.

        :param statistics: The Statistics object to append.
        """
        if not isinstance(statistics, Statistics):
            raise ValueError(f"Statistics object expected, {type(statistics)} received instead.")
        self.uploads.append(statistics)
        self.uploads = sorted(self.uploads, key=lambda h: h.date)

    def get_first(self) -> Statistics:
        """
        Gets the oldest upload in the uploads.

        :return: Oldest upload
        """
        if not self.uploads:
            raise ValueError("No uploads available")
        return self.uploads[0]

    def get_last(self) -> Statistics:
        """
        Gets the newest upload in the uploads.

        :return: Newest upload
        """
        if not self.uploads:
            raise ValueError("No uploads available")
        return self.uploads[-1]
