from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure





T = TypeVar("T", bound="TopologySRv6LANEndXSID")



@_attrs_define
class TopologySRv6LANEndXSID:
    """ 
        Attributes:
            algorithm (int):
            endpoint_behavior (int):
            endpoint_behavior_name (str):
            flags (int): raw: B 0x80, S 0x40, P 0x20
            neighbor_id (str):
            protected (bool): B-flag
            sid (str):
            weight (int):
            sid_structure (TopologySRv6SIDStructure | Unset):
     """

    algorithm: int
    endpoint_behavior: int
    endpoint_behavior_name: str
    flags: int
    neighbor_id: str
    protected: bool
    sid: str
    weight: int
    sid_structure: TopologySRv6SIDStructure | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        algorithm = self.algorithm

        endpoint_behavior = self.endpoint_behavior

        endpoint_behavior_name = self.endpoint_behavior_name

        flags = self.flags

        neighbor_id = self.neighbor_id

        protected = self.protected

        sid = self.sid

        weight = self.weight

        sid_structure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sid_structure, Unset):
            sid_structure = self.sid_structure.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "endpoint-behavior": endpoint_behavior,
            "endpoint-behavior-name": endpoint_behavior_name,
            "flags": flags,
            "neighbor-id": neighbor_id,
            "protected": protected,
            "sid": sid,
            "weight": weight,
        })
        if sid_structure is not UNSET:
            field_dict["sid-structure"] = sid_structure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        endpoint_behavior = d.pop("endpoint-behavior")

        endpoint_behavior_name = d.pop("endpoint-behavior-name")

        flags = d.pop("flags")

        neighbor_id = d.pop("neighbor-id")

        protected = d.pop("protected")

        sid = d.pop("sid")

        weight = d.pop("weight")

        _sid_structure = d.pop("sid-structure", UNSET)
        sid_structure: TopologySRv6SIDStructure | Unset
        if isinstance(_sid_structure,  Unset):
            sid_structure = UNSET
        else:
            sid_structure = TopologySRv6SIDStructure.from_dict(_sid_structure)




        topology_s_rv_6lan_end_xsid = cls(
            algorithm=algorithm,
            endpoint_behavior=endpoint_behavior,
            endpoint_behavior_name=endpoint_behavior_name,
            flags=flags,
            neighbor_id=neighbor_id,
            protected=protected,
            sid=sid,
            weight=weight,
            sid_structure=sid_structure,
        )


        topology_s_rv_6lan_end_xsid.additional_properties = d
        return topology_s_rv_6lan_end_xsid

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
