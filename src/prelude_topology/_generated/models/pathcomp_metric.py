from enum import StrEnum

class PathcompMetric(StrEnum):
    METRIC_DELAY = "delay"
    METRIC_IGP = "igp"
    METRIC_TE = "te"

    def __str__(self) -> str:
        return str(self.value)
