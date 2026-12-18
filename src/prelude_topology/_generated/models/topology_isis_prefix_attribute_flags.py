from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyISISPrefixAttributeFlags")



@_attrs_define
class TopologyISISPrefixAttributeFlags:
    """ 
        Attributes:
            anycast (bool): A 0x08
            elc (bool): E 0x10
            external (bool): X 0x80
            node (bool): N 0x20
            re_advertisement (bool): R 0x40: leaked from another level
     """

    anycast: bool
    elc: bool
    external: bool
    node: bool
    re_advertisement: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        anycast = self.anycast

        elc = self.elc

        external = self.external

        node = self.node

        re_advertisement = self.re_advertisement


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "anycast": anycast,
            "elc": elc,
            "external": external,
            "node": node,
            "re-advertisement": re_advertisement,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        anycast = d.pop("anycast")

        elc = d.pop("elc")

        external = d.pop("external")

        node = d.pop("node")

        re_advertisement = d.pop("re-advertisement")

        topology_isis_prefix_attribute_flags = cls(
            anycast=anycast,
            elc=elc,
            external=external,
            node=node,
            re_advertisement=re_advertisement,
        )


        topology_isis_prefix_attribute_flags.additional_properties = d
        return topology_isis_prefix_attribute_flags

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
