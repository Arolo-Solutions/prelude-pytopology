from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyEPESID")



@_attrs_define
class TopologyEPESID:
    """ 
        Attributes:
            backup (bool): B-flag: eligible for protection
            local (bool): L-flag: local significance
            persistent (bool): P-flag: persistently allocated
            sid (int):
            value (bool): V-flag: the SID is a label
            weight (int):
     """

    backup: bool
    local: bool
    persistent: bool
    sid: int
    value: bool
    weight: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        backup = self.backup

        local = self.local

        persistent = self.persistent

        sid = self.sid

        value = self.value

        weight = self.weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "backup": backup,
            "local": local,
            "persistent": persistent,
            "sid": sid,
            "value": value,
            "weight": weight,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        backup = d.pop("backup")

        local = d.pop("local")

        persistent = d.pop("persistent")

        sid = d.pop("sid")

        value = d.pop("value")

        weight = d.pop("weight")

        topology_epesid = cls(
            backup=backup,
            local=local,
            persistent=persistent,
            sid=sid,
            value=value,
            weight=weight,
        )


        topology_epesid.additional_properties = d
        return topology_epesid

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
