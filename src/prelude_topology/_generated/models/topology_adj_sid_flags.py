from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_isis_adj_sid_flags import TopologyISISAdjSIDFlags
  from ..models.topology_ospf_adj_sid_flags import TopologyOSPFAdjSIDFlags





T = TypeVar("T", bound="TopologyAdjSIDFlags")



@_attrs_define
class TopologyAdjSIDFlags:
    """ 
        Attributes:
            raw (int):
            isis (TopologyISISAdjSIDFlags | Unset):
            ospf (TopologyOSPFAdjSIDFlags | Unset):
     """

    raw: int
    isis: TopologyISISAdjSIDFlags | Unset = UNSET
    ospf: TopologyOSPFAdjSIDFlags | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_isis_adj_sid_flags import TopologyISISAdjSIDFlags # noqa: PLC0415
        from ..models.topology_ospf_adj_sid_flags import TopologyOSPFAdjSIDFlags # noqa: PLC0415
        raw = self.raw

        isis: dict[str, Any] | Unset = UNSET
        if not isinstance(self.isis, Unset):
            isis = self.isis.to_dict()

        ospf: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ospf, Unset):
            ospf = self.ospf.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "raw": raw,
        })
        if isis is not UNSET:
            field_dict["isis"] = isis
        if ospf is not UNSET:
            field_dict["ospf"] = ospf

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_isis_adj_sid_flags import TopologyISISAdjSIDFlags # noqa: PLC0415
        from ..models.topology_ospf_adj_sid_flags import TopologyOSPFAdjSIDFlags # noqa: PLC0415
        d = dict(src_dict)
        raw = d.pop("raw")

        _isis = d.pop("isis", UNSET)
        isis: TopologyISISAdjSIDFlags | Unset
        if isinstance(_isis,  Unset):
            isis = UNSET
        else:
            isis = TopologyISISAdjSIDFlags.from_dict(_isis)




        _ospf = d.pop("ospf", UNSET)
        ospf: TopologyOSPFAdjSIDFlags | Unset
        if isinstance(_ospf,  Unset):
            ospf = UNSET
        else:
            ospf = TopologyOSPFAdjSIDFlags.from_dict(_ospf)




        topology_adj_sid_flags = cls(
            raw=raw,
            isis=isis,
            ospf=ospf,
        )


        topology_adj_sid_flags.additional_properties = d
        return topology_adj_sid_flags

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
