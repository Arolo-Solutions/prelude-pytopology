from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologySRMPLSNodeSID")



@_attrs_define
class TopologySRMPLSNodeSID:
    """ 
        Attributes:
            algorithm (int): SR algorithm (0=SPF, 128-255=Flex-Algo)
            index (int): SID index advertised by IGP
            prefix (str): Source prefix (e.g., "1.1.1.1/32")
            sid (int): Label read with the node's own SRGB (PrefixSIDLabel)
     """

    algorithm: int
    index: int
    prefix: str
    sid: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        index = self.index

        prefix = self.prefix

        sid = self.sid


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "index": index,
            "prefix": prefix,
            "sid": sid,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        index = d.pop("index")

        prefix = d.pop("prefix")

        sid = d.pop("sid")

        topology_srmpls_node_sid = cls(
            algorithm=algorithm,
            index=index,
            prefix=prefix,
            sid=sid,
        )


        topology_srmpls_node_sid.additional_properties = d
        return topology_srmpls_node_sid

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
