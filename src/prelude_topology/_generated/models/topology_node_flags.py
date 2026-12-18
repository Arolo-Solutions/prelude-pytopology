from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyNodeFlags")



@_attrs_define
class TopologyNodeFlags:
    """ 
        Attributes:
            abr (bool): B: area border router (OSPF)
            attached (bool): T: attached bit (ISIS ATT), L1 default route (spec 4.9)
            external (bool): E: external (OSPF ASBR)
            overload (bool): O: overload bit (ISIS), never transit (spec 4.2)
            router (bool): R: router bit (OSPFv3)
            v6 (bool): V: V6 bit (OSPFv3)
     """

    abr: bool
    attached: bool
    external: bool
    overload: bool
    router: bool
    v6: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        abr = self.abr

        attached = self.attached

        external = self.external

        overload = self.overload

        router = self.router

        v6 = self.v6


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "abr": abr,
            "attached": attached,
            "external": external,
            "overload": overload,
            "router": router,
            "v6": v6,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        abr = d.pop("abr")

        attached = d.pop("attached")

        external = d.pop("external")

        overload = d.pop("overload")

        router = d.pop("router")

        v6 = d.pop("v6")

        topology_node_flags = cls(
            abr=abr,
            attached=attached,
            external=external,
            overload=overload,
            router=router,
            v6=v6,
        )


        topology_node_flags.additional_properties = d
        return topology_node_flags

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
