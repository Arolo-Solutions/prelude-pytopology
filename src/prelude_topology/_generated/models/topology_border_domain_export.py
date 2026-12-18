from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TopologyBorderDomainExport")



@_attrs_define
class TopologyBorderDomainExport:
    """ 
        Attributes:
            domain (str):
            name (str):
            node_key (str):
            safe_id (str):
            scopes (list[str]):
     """

    domain: str
    name: str
    node_key: str
    safe_id: str
    scopes: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        name = self.name

        node_key = self.node_key

        safe_id = self.safe_id

        scopes = self.scopes




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "name": name,
            "node-key": node_key,
            "safe-id": safe_id,
            "scopes": scopes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        name = d.pop("name")

        node_key = d.pop("node-key")

        safe_id = d.pop("safe-id")

        scopes = cast(list[str], d.pop("scopes"))


        topology_border_domain_export = cls(
            domain=domain,
            name=name,
            node_key=node_key,
            safe_id=safe_id,
            scopes=scopes,
        )


        topology_border_domain_export.additional_properties = d
        return topology_border_domain_export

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
