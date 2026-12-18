from enum import StrEnum

class PathcompOrigin(StrEnum):
    ORIGIN_CODE = "code"
    ORIGIN_PCE = "pce"

    def __str__(self) -> str:
        return str(self.value)
