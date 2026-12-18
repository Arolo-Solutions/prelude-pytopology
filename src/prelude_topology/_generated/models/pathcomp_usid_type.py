from enum import StrEnum

class PathcompUSIDType(StrEnum):
    USID_TYPE_SERVICE = "service"
    USID_TYPE_UA = "uA"
    USID_TYPE_UN = "uN"

    def __str__(self) -> str:
        return str(self.value)
