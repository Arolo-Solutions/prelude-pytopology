from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyPrefixIGPFlags")



@_attrs_define
class TopologyPrefixIGPFlags:
    """ 
        Attributes:
            down (bool): D: IS-IS up/down bit (leaked down)
            local_address (bool): L: OSPF local address
            no_unicast (bool): N: OSPF no unicast
            propagate_nssa (bool): P: OSPF propagate NSSA
     """

    down: bool
    local_address: bool
    no_unicast: bool
    propagate_nssa: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        down = self.down

        local_address = self.local_address

        no_unicast = self.no_unicast

        propagate_nssa = self.propagate_nssa


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "down": down,
            "local-address": local_address,
            "no-unicast": no_unicast,
            "propagate-nssa": propagate_nssa,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        down = d.pop("down")

        local_address = d.pop("local-address")

        no_unicast = d.pop("no-unicast")

        propagate_nssa = d.pop("propagate-nssa")

        topology_prefix_igp_flags = cls(
            down=down,
            local_address=local_address,
            no_unicast=no_unicast,
            propagate_nssa=propagate_nssa,
        )


        topology_prefix_igp_flags.additional_properties = d
        return topology_prefix_igp_flags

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
