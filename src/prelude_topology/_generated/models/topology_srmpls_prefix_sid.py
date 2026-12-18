from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.topology_srmpls_prefix_sid_flags import TopologySRMPLSPrefixSIDFlags





T = TypeVar("T", bound="TopologySRMPLSPrefixSID")



@_attrs_define
class TopologySRMPLSPrefixSID:
    """ 
        Attributes:
            algorithm (int): SR algorithm (0=SPF, 1=strict-SPF, 128-255=Flex-Algo)
            flags (TopologySRMPLSPrefixSIDFlags):
            index (int): SID index advertised by IGP
            sid (int): Label read with the advertiser's own SRGB (PrefixSIDLabel), 0 when unknown
     """

    algorithm: int
    flags: TopologySRMPLSPrefixSIDFlags
    index: int
    sid: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_srmpls_prefix_sid_flags import TopologySRMPLSPrefixSIDFlags # noqa: PLC0415
        algorithm = self.algorithm

        flags = self.flags.to_dict()

        index = self.index

        sid = self.sid


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "flags": flags,
            "index": index,
            "sid": sid,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_srmpls_prefix_sid_flags import TopologySRMPLSPrefixSIDFlags # noqa: PLC0415
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        flags = TopologySRMPLSPrefixSIDFlags.from_dict(d.pop("flags"))




        index = d.pop("index")

        sid = d.pop("sid")

        topology_srmpls_prefix_sid = cls(
            algorithm=algorithm,
            flags=flags,
            index=index,
            sid=sid,
        )


        topology_srmpls_prefix_sid.additional_properties = d
        return topology_srmpls_prefix_sid

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
