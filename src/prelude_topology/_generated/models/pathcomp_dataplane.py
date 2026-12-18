from enum import StrEnum

class PathcompDataplane(StrEnum):
    DATAPLANE_IP = "ip"
    DATAPLANE_SRMPLS = "sr-mpls"
    DATAPLANE_S_RV_6 = "srv6"

    def __str__(self) -> str:
        return str(self.value)
