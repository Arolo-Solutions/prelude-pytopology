from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_border_domain_export import TopologyBorderDomainExport





T = TypeVar("T", bound="TopologyBorderNodeExport")



@_attrs_define
class TopologyBorderNodeExport:
    """ 
        Attributes:
            border_domains (list[TopologyBorderDomainExport]):
            connected_set (str):
            id (str):
            name (str):
            te_router_id (str | Unset):
            te_router_id_v6 (str | Unset):
     """

    border_domains: list[TopologyBorderDomainExport]
    connected_set: str
    id: str
    name: str
    te_router_id: str | Unset = UNSET
    te_router_id_v6: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_border_domain_export import TopologyBorderDomainExport # noqa: PLC0415
        border_domains = []
        for border_domains_item_data in self.border_domains:
            border_domains_item = border_domains_item_data.to_dict()
            border_domains.append(border_domains_item)



        connected_set = self.connected_set

        id = self.id

        name = self.name

        te_router_id = self.te_router_id

        te_router_id_v6 = self.te_router_id_v6


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "border-domains": border_domains,
            "connected-set": connected_set,
            "id": id,
            "name": name,
        })
        if te_router_id is not UNSET:
            field_dict["te-router-id"] = te_router_id
        if te_router_id_v6 is not UNSET:
            field_dict["te-router-id-v6"] = te_router_id_v6

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_border_domain_export import TopologyBorderDomainExport # noqa: PLC0415
        d = dict(src_dict)
        border_domains = []
        _border_domains = d.pop("border-domains")
        for border_domains_item_data in (_border_domains):
            border_domains_item = TopologyBorderDomainExport.from_dict(border_domains_item_data)



            border_domains.append(border_domains_item)


        connected_set = d.pop("connected-set")

        id = d.pop("id")

        name = d.pop("name")

        te_router_id = d.pop("te-router-id", UNSET)

        te_router_id_v6 = d.pop("te-router-id-v6", UNSET)

        topology_border_node_export = cls(
            border_domains=border_domains,
            connected_set=connected_set,
            id=id,
            name=name,
            te_router_id=te_router_id,
            te_router_id_v6=te_router_id_v6,
        )


        topology_border_node_export.additional_properties = d
        return topology_border_node_export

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
