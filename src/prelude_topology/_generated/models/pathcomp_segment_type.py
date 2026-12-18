from enum import StrEnum

class PathcompSegmentType(StrEnum):
    SEGMENT_ADJACENCY = "adjacency"
    SEGMENT_EPE = "epe"
    SEGMENT_NODE = "node"
    SEGMENT_SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
