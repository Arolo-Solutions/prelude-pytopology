from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyLinkEndExport")



@_attrs_define
class TopologyLinkEndExport:
    """ 
        Attributes:
            domain (str):
            matched_by (str):
            name (str):
            node_key (str):
     """

    domain: str
    matched_by: str
    name: str
    node_key: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        matched_by = self.matched_by

        name = self.name

        node_key = self.node_key


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "matched-by": matched_by,
            "name": name,
            "node-key": node_key,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        matched_by = d.pop("matched-by")

        name = d.pop("name")

        node_key = d.pop("node-key")

        topology_link_end_export = cls(
            domain=domain,
            matched_by=matched_by,
            name=name,
            node_key=node_key,
        )


        topology_link_end_export.additional_properties = d
        return topology_link_end_export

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
