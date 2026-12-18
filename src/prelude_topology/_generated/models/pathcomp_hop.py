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
  from ..models.pathcomp_hop_link import PathcompHopLink
  from ..models.pathcomp_metrics import PathcompMetrics
  from ..models.pathcomp_route import PathcompRoute





T = TypeVar("T", bound="PathcompHop")



@_attrs_define
class PathcompHop:
    """ 
        Attributes:
            border (bool):
            index (int):
            pseudonode (bool):
            border_domains (list[PathcompBorderDomain] | Unset):
            cumulative (PathcompMetrics | Unset):
            domain (str | Unset):
            link (PathcompHopLink | Unset):
            name (str | Unset):
            node_key (str | Unset):
            route (PathcompRoute | Unset):
            segment (int | Unset):
     """

    border: bool
    index: int
    pseudonode: bool
    border_domains: list[PathcompBorderDomain] | Unset = UNSET
    cumulative: PathcompMetrics | Unset = UNSET
    domain: str | Unset = UNSET
    link: PathcompHopLink | Unset = UNSET
    name: str | Unset = UNSET
    node_key: str | Unset = UNSET
    route: PathcompRoute | Unset = UNSET
    segment: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_border_domain import PathcompBorderDomain # noqa: PLC0415
        from ..models.pathcomp_hop_link import PathcompHopLink # noqa: PLC0415
        from ..models.pathcomp_metrics import PathcompMetrics # noqa: PLC0415
        from ..models.pathcomp_route import PathcompRoute # noqa: PLC0415
        border = self.border

        index = self.index

        pseudonode = self.pseudonode

        border_domains: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.border_domains, Unset):
            border_domains = []
            for border_domains_item_data in self.border_domains:
                border_domains_item = border_domains_item_data.to_dict()
                border_domains.append(border_domains_item)



        cumulative: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cumulative, Unset):
            cumulative = self.cumulative.to_dict()

        domain = self.domain

        link: dict[str, Any] | Unset = UNSET
        if not isinstance(self.link, Unset):
            link = self.link.to_dict()

        name = self.name

        node_key = self.node_key

        route: dict[str, Any] | Unset = UNSET
        if not isinstance(self.route, Unset):
            route = self.route.to_dict()

        segment = self.segment


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "border": border,
            "index": index,
            "pseudonode": pseudonode,
        })
        if border_domains is not UNSET:
            field_dict["border-domains"] = border_domains
        if cumulative is not UNSET:
            field_dict["cumulative"] = cumulative
        if domain is not UNSET:
            field_dict["domain"] = domain
        if link is not UNSET:
            field_dict["link"] = link
        if name is not UNSET:
            field_dict["name"] = name
        if node_key is not UNSET:
            field_dict["node-key"] = node_key
        if route is not UNSET:
            field_dict["route"] = route
        if segment is not UNSET:
            field_dict["segment"] = segment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_border_domain import PathcompBorderDomain # noqa: PLC0415
        from ..models.pathcomp_hop_link import PathcompHopLink # noqa: PLC0415
        from ..models.pathcomp_metrics import PathcompMetrics # noqa: PLC0415
        from ..models.pathcomp_route import PathcompRoute # noqa: PLC0415
        d = dict(src_dict)
        border = d.pop("border")

        index = d.pop("index")

        pseudonode = d.pop("pseudonode")

        _border_domains = d.pop("border-domains", UNSET)
        border_domains: list[PathcompBorderDomain] | Unset = UNSET
        if _border_domains is not UNSET:
            border_domains = []
            for border_domains_item_data in _border_domains:
                border_domains_item = PathcompBorderDomain.from_dict(border_domains_item_data)



                border_domains.append(border_domains_item)


        _cumulative = d.pop("cumulative", UNSET)
        cumulative: PathcompMetrics | Unset
        if isinstance(_cumulative,  Unset):
            cumulative = UNSET
        else:
            cumulative = PathcompMetrics.from_dict(_cumulative)




        domain = d.pop("domain", UNSET)

        _link = d.pop("link", UNSET)
        link: PathcompHopLink | Unset
        if isinstance(_link,  Unset):
            link = UNSET
        else:
            link = PathcompHopLink.from_dict(_link)




        name = d.pop("name", UNSET)

        node_key = d.pop("node-key", UNSET)

        _route = d.pop("route", UNSET)
        route: PathcompRoute | Unset
        if isinstance(_route,  Unset):
            route = UNSET
        else:
            route = PathcompRoute.from_dict(_route)




        segment = d.pop("segment", UNSET)

        pathcomp_hop = cls(
            border=border,
            index=index,
            pseudonode=pseudonode,
            border_domains=border_domains,
            cumulative=cumulative,
            domain=domain,
            link=link,
            name=name,
            node_key=node_key,
            route=route,
            segment=segment,
        )


        pathcomp_hop.additional_properties = d
        return pathcomp_hop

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
