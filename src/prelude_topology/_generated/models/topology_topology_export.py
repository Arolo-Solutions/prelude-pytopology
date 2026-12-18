from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_domain_version import TopologyDomainVersion
  from ..models.topology_interconnection_export import TopologyInterconnectionExport
  from ..models.topology_link_export import TopologyLinkExport
  from ..models.topology_node_export import TopologyNodeExport
  from ..models.topology_prefix_export import TopologyPrefixExport
  from ..models.topology_topology_stats import TopologyTopologyStats





T = TypeVar("T", bound="TopologyTopologyExport")



@_attrs_define
class TopologyTopologyExport:
    """ 
        Attributes:
            domain (str):
            links (list[TopologyLinkExport]):
            nodes (list[TopologyNodeExport]):
            prefixes (list[TopologyPrefixExport]):
            stats (TopologyTopologyStats):
            version (int): Version is the topology version of the domain (spec 3.1, P1). The merged
                export of all domains has no single version: it is 0 there and Domains
                gives the version of every domain.
            domains (list[TopologyDomainVersion] | Unset): Domains lists the version of every domain of a merged export,
                sorted by
                domain. It is empty for the export of a single domain.
            interconnection (TopologyInterconnectionExport | Unset):
     """

    domain: str
    links: list[TopologyLinkExport]
    nodes: list[TopologyNodeExport]
    prefixes: list[TopologyPrefixExport]
    stats: TopologyTopologyStats
    version: int
    domains: list[TopologyDomainVersion] | Unset = UNSET
    interconnection: TopologyInterconnectionExport | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_domain_version import TopologyDomainVersion # noqa: PLC0415
        from ..models.topology_interconnection_export import TopologyInterconnectionExport # noqa: PLC0415
        from ..models.topology_link_export import TopologyLinkExport # noqa: PLC0415
        from ..models.topology_node_export import TopologyNodeExport # noqa: PLC0415
        from ..models.topology_prefix_export import TopologyPrefixExport # noqa: PLC0415
        from ..models.topology_topology_stats import TopologyTopologyStats # noqa: PLC0415
        domain = self.domain

        links = []
        for links_item_data in self.links:
            links_item = links_item_data.to_dict()
            links.append(links_item)



        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = nodes_item_data.to_dict()
            nodes.append(nodes_item)



        prefixes = []
        for prefixes_item_data in self.prefixes:
            prefixes_item = prefixes_item_data.to_dict()
            prefixes.append(prefixes_item)



        stats = self.stats.to_dict()

        version = self.version

        domains: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.domains, Unset):
            domains = []
            for domains_item_data in self.domains:
                domains_item = domains_item_data.to_dict()
                domains.append(domains_item)



        interconnection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interconnection, Unset):
            interconnection = self.interconnection.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "links": links,
            "nodes": nodes,
            "prefixes": prefixes,
            "stats": stats,
            "version": version,
        })
        if domains is not UNSET:
            field_dict["domains"] = domains
        if interconnection is not UNSET:
            field_dict["interconnection"] = interconnection

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_domain_version import TopologyDomainVersion # noqa: PLC0415
        from ..models.topology_interconnection_export import TopologyInterconnectionExport # noqa: PLC0415
        from ..models.topology_link_export import TopologyLinkExport # noqa: PLC0415
        from ..models.topology_node_export import TopologyNodeExport # noqa: PLC0415
        from ..models.topology_prefix_export import TopologyPrefixExport # noqa: PLC0415
        from ..models.topology_topology_stats import TopologyTopologyStats # noqa: PLC0415
        d = dict(src_dict)
        domain = d.pop("domain")

        links = []
        _links = d.pop("links")
        for links_item_data in (_links):
            links_item = TopologyLinkExport.from_dict(links_item_data)



            links.append(links_item)


        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in (_nodes):
            nodes_item = TopologyNodeExport.from_dict(nodes_item_data)



            nodes.append(nodes_item)


        prefixes = []
        _prefixes = d.pop("prefixes")
        for prefixes_item_data in (_prefixes):
            prefixes_item = TopologyPrefixExport.from_dict(prefixes_item_data)



            prefixes.append(prefixes_item)


        stats = TopologyTopologyStats.from_dict(d.pop("stats"))




        version = d.pop("version")

        _domains = d.pop("domains", UNSET)
        domains: list[TopologyDomainVersion] | Unset = UNSET
        if _domains is not UNSET:
            domains = []
            for domains_item_data in _domains:
                domains_item = TopologyDomainVersion.from_dict(domains_item_data)



                domains.append(domains_item)


        _interconnection = d.pop("interconnection", UNSET)
        interconnection: TopologyInterconnectionExport | Unset
        if isinstance(_interconnection,  Unset):
            interconnection = UNSET
        else:
            interconnection = TopologyInterconnectionExport.from_dict(_interconnection)




        topology_topology_export = cls(
            domain=domain,
            links=links,
            nodes=nodes,
            prefixes=prefixes,
            stats=stats,
            version=version,
            domains=domains,
            interconnection=interconnection,
        )


        topology_topology_export.additional_properties = d
        return topology_topology_export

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
