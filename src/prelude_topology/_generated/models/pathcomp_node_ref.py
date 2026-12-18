from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_border_domain import PathcompBorderDomain





T = TypeVar("T", bound="PathcompNodeRef")



@_attrs_define
class PathcompNodeRef:
    """ 
        Attributes:
            border_domains (list[PathcompBorderDomain] | Unset):
            domain (str | Unset):
            name (str | Unset):
            node_key (str | Unset):
            prefix (str | Unset):
            router_id (str | Unset):
     """

    border_domains: list[PathcompBorderDomain] | Unset = UNSET
    domain: str | Unset = UNSET
    name: str | Unset = UNSET
    node_key: str | Unset = UNSET
    prefix: str | Unset = UNSET
    router_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_border_domain import PathcompBorderDomain # noqa: PLC0415
        border_domains: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.border_domains, Unset):
            border_domains = []
            for border_domains_item_data in self.border_domains:
                border_domains_item = border_domains_item_data.to_dict()
                border_domains.append(border_domains_item)



        domain = self.domain

        name = self.name

        node_key = self.node_key

        prefix = self.prefix

        router_id = self.router_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if border_domains is not UNSET:
            field_dict["border-domains"] = border_domains
        if domain is not UNSET:
            field_dict["domain"] = domain
        if name is not UNSET:
            field_dict["name"] = name
        if node_key is not UNSET:
            field_dict["node-key"] = node_key
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if router_id is not UNSET:
            field_dict["router-id"] = router_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_border_domain import PathcompBorderDomain # noqa: PLC0415
        d = dict(src_dict)
        _border_domains = d.pop("border-domains", UNSET)
        border_domains: list[PathcompBorderDomain] | Unset = UNSET
        if _border_domains is not UNSET:
            border_domains = []
            for border_domains_item_data in _border_domains:
                border_domains_item = PathcompBorderDomain.from_dict(border_domains_item_data)



                border_domains.append(border_domains_item)


        domain = d.pop("domain", UNSET)

        name = d.pop("name", UNSET)

        node_key = d.pop("node-key", UNSET)

        prefix = d.pop("prefix", UNSET)

        router_id = d.pop("router-id", UNSET)

        pathcomp_node_ref = cls(
            border_domains=border_domains,
            domain=domain,
            name=name,
            node_key=node_key,
            prefix=prefix,
            router_id=router_id,
        )


        pathcomp_node_ref.additional_properties = d
        return pathcomp_node_ref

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
