from enum import StrEnum

class PathcompComputation(StrEnum):
    COMPUTATION_CUSTOM = "custom"
    COMPUTATION_DYNAMIC = "dynamic"
    COMPUTATION_EXPLICIT = "explicit"

    def __str__(self) -> str:
        return str(self.value)
