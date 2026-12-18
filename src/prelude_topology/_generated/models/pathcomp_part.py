from enum import StrEnum

class PathcompPart(StrEnum):
    PART_ATOMIC_PATH = "atomic-path"
    PART_SID_LIST = "sid-list"

    def __str__(self) -> str:
        return str(self.value)
