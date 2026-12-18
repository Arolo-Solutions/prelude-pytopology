from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyOSPFv3PrefixAttributeFlags")



@_attrs_define
class TopologyOSPFv3PrefixAttributeFlags:
    """ 
        Attributes:
            anycast (bool): AC 0x80
            down (bool): DN 0x10
            elc (bool): E 0x40
            local_address (bool): LA 0x02
            no_unicast (bool): NU 0x01
            node (bool): N 0x20
            propagate (bool): P 0x08
     """

    anycast: bool
    down: bool
    elc: bool
    local_address: bool
    no_unicast: bool
    node: bool
    propagate: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        anycast = self.anycast

        down = self.down

        elc = self.elc

        local_address = self.local_address

        no_unicast = self.no_unicast

        node = self.node

        propagate = self.propagate


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "anycast": anycast,
            "down": down,
            "elc": elc,
            "local-address": local_address,
            "no-unicast": no_unicast,
            "node": node,
            "propagate": propagate,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        anycast = d.pop("anycast")

        down = d.pop("down")

        elc = d.pop("elc")

        local_address = d.pop("local-address")

        no_unicast = d.pop("no-unicast")

        node = d.pop("node")

        propagate = d.pop("propagate")

        topology_osp_fv_3_prefix_attribute_flags = cls(
            anycast=anycast,
            down=down,
            elc=elc,
            local_address=local_address,
            no_unicast=no_unicast,
            node=node,
            propagate=propagate,
        )


        topology_osp_fv_3_prefix_attribute_flags.additional_properties = d
        return topology_osp_fv_3_prefix_attribute_flags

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
