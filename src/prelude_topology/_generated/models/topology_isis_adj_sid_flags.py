from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyISISAdjSIDFlags")



@_attrs_define
class TopologyISISAdjSIDFlags:
    """ 
        Attributes:
            backup (bool): B 0x40: protected
            ipv6 (bool): F 0x80: address family IPv6
            local (bool): L 0x10: local significance
            persistent (bool): P 0x04: persistently allocated
            set_ (bool): S 0x08: adjacency set
            value (bool): V 0x20: the SID is a label
     """

    backup: bool
    ipv6: bool
    local: bool
    persistent: bool
    set_: bool
    value: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        backup = self.backup

        ipv6 = self.ipv6

        local = self.local

        persistent = self.persistent

        set_ = self.set_

        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "backup": backup,
            "ipv6": ipv6,
            "local": local,
            "persistent": persistent,
            "set": set_,
            "value": value,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        backup = d.pop("backup")

        ipv6 = d.pop("ipv6")

        local = d.pop("local")

        persistent = d.pop("persistent")

        set_ = d.pop("set")

        value = d.pop("value")

        topology_isis_adj_sid_flags = cls(
            backup=backup,
            ipv6=ipv6,
            local=local,
            persistent=persistent,
            set_=set_,
            value=value,
        )


        topology_isis_adj_sid_flags.additional_properties = d
        return topology_isis_adj_sid_flags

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
