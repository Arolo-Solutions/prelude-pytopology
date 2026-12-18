from enum import StrEnum

class PathcompAdjacencyProtection(StrEnum):
    ADJACENCY_PROTECTED_ONLY = "protected-only"
    ADJACENCY_PROTECTED_PREFERRED = "protected-preferred"
    ADJACENCY_UNPROTECTED_ONLY = "unprotected-only"
    ADJACENCY_UNPROTECTED_PREFERRED = "unprotected-preferred"

    def __str__(self) -> str:
        return str(self.value)
