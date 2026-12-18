from enum import StrEnum

class PathcompAddressFamily(StrEnum):
    ADDRESS_FAMILY_I_PV_4 = "ipv4"
    ADDRESS_FAMILY_I_PV_6 = "ipv6"

    def __str__(self) -> str:
        return str(self.value)
