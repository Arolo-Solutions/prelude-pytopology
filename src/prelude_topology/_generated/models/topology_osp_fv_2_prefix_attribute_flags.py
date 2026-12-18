from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyOSPFv2PrefixAttributeFlags")



@_attrs_define
class TopologyOSPFv2PrefixAttributeFlags:
    """ 
        Attributes:
            anycast (bool): AC 0x10
            attach (bool): A 0x80
            elc (bool): E 0x20
            node (bool): N 0x40
     """

    anycast: bool
    attach: bool
    elc: bool
    node: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        anycast = self.anycast

        attach = self.attach

        elc = self.elc

        node = self.node


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "anycast": anycast,
            "attach": attach,
            "elc": elc,
            "node": node,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        anycast = d.pop("anycast")

        attach = d.pop("attach")

        elc = d.pop("elc")

        node = d.pop("node")

        topology_osp_fv_2_prefix_attribute_flags = cls(
            anycast=anycast,
            attach=attach,
            elc=elc,
            node=node,
        )


        topology_osp_fv_2_prefix_attribute_flags.additional_properties = d
        return topology_osp_fv_2_prefix_attribute_flags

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
