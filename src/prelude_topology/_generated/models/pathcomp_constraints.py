from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_endpoint import PathcompEndpoint
  from ..models.pathcomp_link_ref import PathcompLinkRef
  from ..models.pathcomp_max_cost import PathcompMaxCost
  from ..models.pathcomp_min_bandwidth import PathcompMinBandwidth





T = TypeVar("T", bound="PathcompConstraints")



@_attrs_define
class PathcompConstraints:
    """ 
        Attributes:
            exclude_any (list[int] | Unset):
            exclude_domains (list[str] | Unset):
            exclude_links (list[PathcompLinkRef] | Unset):
            exclude_nodes (list[PathcompEndpoint] | Unset):
            exclude_srlgs (list[int] | Unset):
            include_all (list[int] | Unset):
            include_any (list[int] | Unset):
            max_cost (PathcompMaxCost | Unset):
            min_bandwidth (PathcompMinBandwidth | Unset):
     """

    exclude_any: list[int] | Unset = UNSET
    exclude_domains: list[str] | Unset = UNSET
    exclude_links: list[PathcompLinkRef] | Unset = UNSET
    exclude_nodes: list[PathcompEndpoint] | Unset = UNSET
    exclude_srlgs: list[int] | Unset = UNSET
    include_all: list[int] | Unset = UNSET
    include_any: list[int] | Unset = UNSET
    max_cost: PathcompMaxCost | Unset = UNSET
    min_bandwidth: PathcompMinBandwidth | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_endpoint import PathcompEndpoint # noqa: PLC0415
        from ..models.pathcomp_link_ref import PathcompLinkRef # noqa: PLC0415
        from ..models.pathcomp_max_cost import PathcompMaxCost # noqa: PLC0415
        from ..models.pathcomp_min_bandwidth import PathcompMinBandwidth # noqa: PLC0415
        exclude_any: list[int] | Unset = UNSET
        if not isinstance(self.exclude_any, Unset):
            exclude_any = self.exclude_any



        exclude_domains: list[str] | Unset = UNSET
        if not isinstance(self.exclude_domains, Unset):
            exclude_domains = self.exclude_domains



        exclude_links: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exclude_links, Unset):
            exclude_links = []
            for exclude_links_item_data in self.exclude_links:
                exclude_links_item = exclude_links_item_data.to_dict()
                exclude_links.append(exclude_links_item)



        exclude_nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exclude_nodes, Unset):
            exclude_nodes = []
            for exclude_nodes_item_data in self.exclude_nodes:
                exclude_nodes_item = exclude_nodes_item_data.to_dict()
                exclude_nodes.append(exclude_nodes_item)



        exclude_srlgs: list[int] | Unset = UNSET
        if not isinstance(self.exclude_srlgs, Unset):
            exclude_srlgs = self.exclude_srlgs



        include_all: list[int] | Unset = UNSET
        if not isinstance(self.include_all, Unset):
            include_all = self.include_all



        include_any: list[int] | Unset = UNSET
        if not isinstance(self.include_any, Unset):
            include_any = self.include_any



        max_cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.max_cost, Unset):
            max_cost = self.max_cost.to_dict()

        min_bandwidth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_bandwidth, Unset):
            min_bandwidth = self.min_bandwidth.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if exclude_any is not UNSET:
            field_dict["exclude-any"] = exclude_any
        if exclude_domains is not UNSET:
            field_dict["exclude-domains"] = exclude_domains
        if exclude_links is not UNSET:
            field_dict["exclude-links"] = exclude_links
        if exclude_nodes is not UNSET:
            field_dict["exclude-nodes"] = exclude_nodes
        if exclude_srlgs is not UNSET:
            field_dict["exclude-srlgs"] = exclude_srlgs
        if include_all is not UNSET:
            field_dict["include-all"] = include_all
        if include_any is not UNSET:
            field_dict["include-any"] = include_any
        if max_cost is not UNSET:
            field_dict["max-cost"] = max_cost
        if min_bandwidth is not UNSET:
            field_dict["min-bandwidth"] = min_bandwidth

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_endpoint import PathcompEndpoint # noqa: PLC0415
        from ..models.pathcomp_link_ref import PathcompLinkRef # noqa: PLC0415
        from ..models.pathcomp_max_cost import PathcompMaxCost # noqa: PLC0415
        from ..models.pathcomp_min_bandwidth import PathcompMinBandwidth # noqa: PLC0415
        d = dict(src_dict)
        exclude_any = cast(list[int], d.pop("exclude-any", UNSET))


        exclude_domains = cast(list[str], d.pop("exclude-domains", UNSET))


        _exclude_links = d.pop("exclude-links", UNSET)
        exclude_links: list[PathcompLinkRef] | Unset = UNSET
        if _exclude_links is not UNSET:
            exclude_links = []
            for exclude_links_item_data in _exclude_links:
                exclude_links_item = PathcompLinkRef.from_dict(exclude_links_item_data)



                exclude_links.append(exclude_links_item)


        _exclude_nodes = d.pop("exclude-nodes", UNSET)
        exclude_nodes: list[PathcompEndpoint] | Unset = UNSET
        if _exclude_nodes is not UNSET:
            exclude_nodes = []
            for exclude_nodes_item_data in _exclude_nodes:
                exclude_nodes_item = PathcompEndpoint.from_dict(exclude_nodes_item_data)



                exclude_nodes.append(exclude_nodes_item)


        exclude_srlgs = cast(list[int], d.pop("exclude-srlgs", UNSET))


        include_all = cast(list[int], d.pop("include-all", UNSET))


        include_any = cast(list[int], d.pop("include-any", UNSET))


        _max_cost = d.pop("max-cost", UNSET)
        max_cost: PathcompMaxCost | Unset
        if isinstance(_max_cost,  Unset):
            max_cost = UNSET
        else:
            max_cost = PathcompMaxCost.from_dict(_max_cost)




        _min_bandwidth = d.pop("min-bandwidth", UNSET)
        min_bandwidth: PathcompMinBandwidth | Unset
        if isinstance(_min_bandwidth,  Unset):
            min_bandwidth = UNSET
        else:
            min_bandwidth = PathcompMinBandwidth.from_dict(_min_bandwidth)




        pathcomp_constraints = cls(
            exclude_any=exclude_any,
            exclude_domains=exclude_domains,
            exclude_links=exclude_links,
            exclude_nodes=exclude_nodes,
            exclude_srlgs=exclude_srlgs,
            include_all=include_all,
            include_any=include_any,
            max_cost=max_cost,
            min_bandwidth=min_bandwidth,
        )


        pathcomp_constraints.additional_properties = d
        return pathcomp_constraints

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
