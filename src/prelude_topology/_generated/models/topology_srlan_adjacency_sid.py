from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_adj_sid_flags import TopologyAdjSIDFlags





T = TypeVar("T", bound="TopologySRLANAdjacencySID")



@_attrs_define
class TopologySRLANAdjacencySID:
    """ 
        Attributes:
            neighbor_id (str):
            protected (bool):
            sid (int):
            flags (TopologyAdjSIDFlags | Unset):
            weight (int | Unset):
     """

    neighbor_id: str
    protected: bool
    sid: int
    flags: TopologyAdjSIDFlags | Unset = UNSET
    weight: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_adj_sid_flags import TopologyAdjSIDFlags # noqa: PLC0415
        neighbor_id = self.neighbor_id

        protected = self.protected

        sid = self.sid

        flags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flags, Unset):
            flags = self.flags.to_dict()

        weight = self.weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "neighbor-id": neighbor_id,
            "protected": protected,
            "sid": sid,
        })
        if flags is not UNSET:
            field_dict["flags"] = flags
        if weight is not UNSET:
            field_dict["weight"] = weight

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_adj_sid_flags import TopologyAdjSIDFlags # noqa: PLC0415
        d = dict(src_dict)
        neighbor_id = d.pop("neighbor-id")

        protected = d.pop("protected")

        sid = d.pop("sid")

        _flags = d.pop("flags", UNSET)
        flags: TopologyAdjSIDFlags | Unset
        if isinstance(_flags,  Unset):
            flags = UNSET
        else:
            flags = TopologyAdjSIDFlags.from_dict(_flags)




        weight = d.pop("weight", UNSET)

        topology_srlan_adjacency_sid = cls(
            neighbor_id=neighbor_id,
            protected=protected,
            sid=sid,
            flags=flags,
            weight=weight,
        )


        topology_srlan_adjacency_sid.additional_properties = d
        return topology_srlan_adjacency_sid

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
