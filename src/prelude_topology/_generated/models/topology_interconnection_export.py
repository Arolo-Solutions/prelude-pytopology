from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_border_node_export import TopologyBorderNodeExport
  from ..models.topology_connected_set_export import TopologyConnectedSetExport
  from ..models.topology_epes_rv_6sid_export import TopologyEPESRv6SIDExport
  from ..models.topology_inter_as_link_export import TopologyInterASLinkExport
  from ..models.topology_interconnection_domain_exp import TopologyInterconnectionDomainExp
  from ..models.topology_te_router_id_conflict_export import TopologyTERouterIDConflictExport





T = TypeVar("T", bound="TopologyInterconnectionExport")



@_attrs_define
class TopologyInterconnectionExport:
    """ 
        Attributes:
            border_nodes (list[TopologyBorderNodeExport]):
            conflicts (list[TopologyTERouterIDConflictExport]):
            connected_sets (list[TopologyConnectedSetExport]):
            domains (list[TopologyInterconnectionDomainExp]):
            exit_links (list[TopologyInterASLinkExport]):
            inter_as_links (list[TopologyInterASLinkExport]):
            srv6_peer_node_sids (list[TopologyEPESRv6SIDExport]):
            unresolved_links (list[TopologyInterASLinkExport]):
            version (int): Version is the interconnection version (spec 4.1, 8).
            epe_sessions (list[TopologyInterASLinkExport] | Unset): Sessions are the session NLRIs of the BGP sessions
                described link by
                link (kind "session", question TP3-1); omitted when there is none.
     """

    border_nodes: list[TopologyBorderNodeExport]
    conflicts: list[TopologyTERouterIDConflictExport]
    connected_sets: list[TopologyConnectedSetExport]
    domains: list[TopologyInterconnectionDomainExp]
    exit_links: list[TopologyInterASLinkExport]
    inter_as_links: list[TopologyInterASLinkExport]
    srv6_peer_node_sids: list[TopologyEPESRv6SIDExport]
    unresolved_links: list[TopologyInterASLinkExport]
    version: int
    epe_sessions: list[TopologyInterASLinkExport] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_border_node_export import TopologyBorderNodeExport # noqa: PLC0415
        from ..models.topology_connected_set_export import TopologyConnectedSetExport # noqa: PLC0415
        from ..models.topology_epes_rv_6sid_export import TopologyEPESRv6SIDExport # noqa: PLC0415
        from ..models.topology_inter_as_link_export import TopologyInterASLinkExport # noqa: PLC0415
        from ..models.topology_interconnection_domain_exp import TopologyInterconnectionDomainExp # noqa: PLC0415
        from ..models.topology_te_router_id_conflict_export import TopologyTERouterIDConflictExport # noqa: PLC0415
        border_nodes = []
        for border_nodes_item_data in self.border_nodes:
            border_nodes_item = border_nodes_item_data.to_dict()
            border_nodes.append(border_nodes_item)



        conflicts = []
        for conflicts_item_data in self.conflicts:
            conflicts_item = conflicts_item_data.to_dict()
            conflicts.append(conflicts_item)



        connected_sets = []
        for connected_sets_item_data in self.connected_sets:
            connected_sets_item = connected_sets_item_data.to_dict()
            connected_sets.append(connected_sets_item)



        domains = []
        for domains_item_data in self.domains:
            domains_item = domains_item_data.to_dict()
            domains.append(domains_item)



        exit_links = []
        for exit_links_item_data in self.exit_links:
            exit_links_item = exit_links_item_data.to_dict()
            exit_links.append(exit_links_item)



        inter_as_links = []
        for inter_as_links_item_data in self.inter_as_links:
            inter_as_links_item = inter_as_links_item_data.to_dict()
            inter_as_links.append(inter_as_links_item)



        srv6_peer_node_sids = []
        for srv6_peer_node_sids_item_data in self.srv6_peer_node_sids:
            srv6_peer_node_sids_item = srv6_peer_node_sids_item_data.to_dict()
            srv6_peer_node_sids.append(srv6_peer_node_sids_item)



        unresolved_links = []
        for unresolved_links_item_data in self.unresolved_links:
            unresolved_links_item = unresolved_links_item_data.to_dict()
            unresolved_links.append(unresolved_links_item)



        version = self.version

        epe_sessions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.epe_sessions, Unset):
            epe_sessions = []
            for epe_sessions_item_data in self.epe_sessions:
                epe_sessions_item = epe_sessions_item_data.to_dict()
                epe_sessions.append(epe_sessions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "border-nodes": border_nodes,
            "conflicts": conflicts,
            "connected-sets": connected_sets,
            "domains": domains,
            "exit-links": exit_links,
            "inter-as-links": inter_as_links,
            "srv6-peer-node-sids": srv6_peer_node_sids,
            "unresolved-links": unresolved_links,
            "version": version,
        })
        if epe_sessions is not UNSET:
            field_dict["epe-sessions"] = epe_sessions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_border_node_export import TopologyBorderNodeExport # noqa: PLC0415
        from ..models.topology_connected_set_export import TopologyConnectedSetExport # noqa: PLC0415
        from ..models.topology_epes_rv_6sid_export import TopologyEPESRv6SIDExport # noqa: PLC0415
        from ..models.topology_inter_as_link_export import TopologyInterASLinkExport # noqa: PLC0415
        from ..models.topology_interconnection_domain_exp import TopologyInterconnectionDomainExp # noqa: PLC0415
        from ..models.topology_te_router_id_conflict_export import TopologyTERouterIDConflictExport # noqa: PLC0415
        d = dict(src_dict)
        border_nodes = []
        _border_nodes = d.pop("border-nodes")
        for border_nodes_item_data in (_border_nodes):
            border_nodes_item = TopologyBorderNodeExport.from_dict(border_nodes_item_data)



            border_nodes.append(border_nodes_item)


        conflicts = []
        _conflicts = d.pop("conflicts")
        for conflicts_item_data in (_conflicts):
            conflicts_item = TopologyTERouterIDConflictExport.from_dict(conflicts_item_data)



            conflicts.append(conflicts_item)


        connected_sets = []
        _connected_sets = d.pop("connected-sets")
        for connected_sets_item_data in (_connected_sets):
            connected_sets_item = TopologyConnectedSetExport.from_dict(connected_sets_item_data)



            connected_sets.append(connected_sets_item)


        domains = []
        _domains = d.pop("domains")
        for domains_item_data in (_domains):
            domains_item = TopologyInterconnectionDomainExp.from_dict(domains_item_data)



            domains.append(domains_item)


        exit_links = []
        _exit_links = d.pop("exit-links")
        for exit_links_item_data in (_exit_links):
            exit_links_item = TopologyInterASLinkExport.from_dict(exit_links_item_data)



            exit_links.append(exit_links_item)


        inter_as_links = []
        _inter_as_links = d.pop("inter-as-links")
        for inter_as_links_item_data in (_inter_as_links):
            inter_as_links_item = TopologyInterASLinkExport.from_dict(inter_as_links_item_data)



            inter_as_links.append(inter_as_links_item)


        srv6_peer_node_sids = []
        _srv6_peer_node_sids = d.pop("srv6-peer-node-sids")
        for srv6_peer_node_sids_item_data in (_srv6_peer_node_sids):
            srv6_peer_node_sids_item = TopologyEPESRv6SIDExport.from_dict(srv6_peer_node_sids_item_data)



            srv6_peer_node_sids.append(srv6_peer_node_sids_item)


        unresolved_links = []
        _unresolved_links = d.pop("unresolved-links")
        for unresolved_links_item_data in (_unresolved_links):
            unresolved_links_item = TopologyInterASLinkExport.from_dict(unresolved_links_item_data)



            unresolved_links.append(unresolved_links_item)


        version = d.pop("version")

        _epe_sessions = d.pop("epe-sessions", UNSET)
        epe_sessions: list[TopologyInterASLinkExport] | Unset = UNSET
        if _epe_sessions is not UNSET:
            epe_sessions = []
            for epe_sessions_item_data in _epe_sessions:
                epe_sessions_item = TopologyInterASLinkExport.from_dict(epe_sessions_item_data)



                epe_sessions.append(epe_sessions_item)


        topology_interconnection_export = cls(
            border_nodes=border_nodes,
            conflicts=conflicts,
            connected_sets=connected_sets,
            domains=domains,
            exit_links=exit_links,
            inter_as_links=inter_as_links,
            srv6_peer_node_sids=srv6_peer_node_sids,
            unresolved_links=unresolved_links,
            version=version,
            epe_sessions=epe_sessions,
        )


        topology_interconnection_export.additional_properties = d
        return topology_interconnection_export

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
