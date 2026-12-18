from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TopologyTERouterIDConflictExport")



@_attrs_define
class TopologyTERouterIDConflictExport:
    """ 
        Attributes:
            domain (str):
            node_keys (list[str]):
            te_router_id (str):
     """

    domain: str
    node_keys: list[str]
    te_router_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        node_keys = self.node_keys



        te_router_id = self.te_router_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "node-keys": node_keys,
            "te-router-id": te_router_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        node_keys = cast(list[str], d.pop("node-keys"))


        te_router_id = d.pop("te-router-id")

        topology_te_router_id_conflict_export = cls(
            domain=domain,
            node_keys=node_keys,
            te_router_id=te_router_id,
        )


        topology_te_router_id_conflict_export.additional_properties = d
        return topology_te_router_id_conflict_export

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
