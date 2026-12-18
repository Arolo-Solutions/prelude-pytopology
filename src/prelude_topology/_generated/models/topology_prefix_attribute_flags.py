from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_isis_prefix_attribute_flags import TopologyISISPrefixAttributeFlags
  from ..models.topology_osp_fv_2_prefix_attribute_flags import TopologyOSPFv2PrefixAttributeFlags
  from ..models.topology_osp_fv_3_prefix_attribute_flags import TopologyOSPFv3PrefixAttributeFlags





T = TypeVar("T", bound="TopologyPrefixAttributeFlags")



@_attrs_define
class TopologyPrefixAttributeFlags:
    """ 
        Attributes:
            raw (str):
            isis (TopologyISISPrefixAttributeFlags | Unset):
            ospfv2 (TopologyOSPFv2PrefixAttributeFlags | Unset):
            ospfv3 (TopologyOSPFv3PrefixAttributeFlags | Unset):
     """

    raw: str
    isis: TopologyISISPrefixAttributeFlags | Unset = UNSET
    ospfv2: TopologyOSPFv2PrefixAttributeFlags | Unset = UNSET
    ospfv3: TopologyOSPFv3PrefixAttributeFlags | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_isis_prefix_attribute_flags import TopologyISISPrefixAttributeFlags # noqa: PLC0415
        from ..models.topology_osp_fv_2_prefix_attribute_flags import TopologyOSPFv2PrefixAttributeFlags # noqa: PLC0415
        from ..models.topology_osp_fv_3_prefix_attribute_flags import TopologyOSPFv3PrefixAttributeFlags # noqa: PLC0415
        raw = self.raw

        isis: dict[str, Any] | Unset = UNSET
        if not isinstance(self.isis, Unset):
            isis = self.isis.to_dict()

        ospfv2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ospfv2, Unset):
            ospfv2 = self.ospfv2.to_dict()

        ospfv3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ospfv3, Unset):
            ospfv3 = self.ospfv3.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "raw": raw,
        })
        if isis is not UNSET:
            field_dict["isis"] = isis
        if ospfv2 is not UNSET:
            field_dict["ospfv2"] = ospfv2
        if ospfv3 is not UNSET:
            field_dict["ospfv3"] = ospfv3

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_isis_prefix_attribute_flags import TopologyISISPrefixAttributeFlags # noqa: PLC0415
        from ..models.topology_osp_fv_2_prefix_attribute_flags import TopologyOSPFv2PrefixAttributeFlags # noqa: PLC0415
        from ..models.topology_osp_fv_3_prefix_attribute_flags import TopologyOSPFv3PrefixAttributeFlags # noqa: PLC0415
        d = dict(src_dict)
        raw = d.pop("raw")

        _isis = d.pop("isis", UNSET)
        isis: TopologyISISPrefixAttributeFlags | Unset
        if isinstance(_isis,  Unset):
            isis = UNSET
        else:
            isis = TopologyISISPrefixAttributeFlags.from_dict(_isis)




        _ospfv2 = d.pop("ospfv2", UNSET)
        ospfv2: TopologyOSPFv2PrefixAttributeFlags | Unset
        if isinstance(_ospfv2,  Unset):
            ospfv2 = UNSET
        else:
            ospfv2 = TopologyOSPFv2PrefixAttributeFlags.from_dict(_ospfv2)




        _ospfv3 = d.pop("ospfv3", UNSET)
        ospfv3: TopologyOSPFv3PrefixAttributeFlags | Unset
        if isinstance(_ospfv3,  Unset):
            ospfv3 = UNSET
        else:
            ospfv3 = TopologyOSPFv3PrefixAttributeFlags.from_dict(_ospfv3)




        topology_prefix_attribute_flags = cls(
            raw=raw,
            isis=isis,
            ospfv2=ospfv2,
            ospfv3=ospfv3,
        )


        topology_prefix_attribute_flags.additional_properties = d
        return topology_prefix_attribute_flags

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
