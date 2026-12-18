from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_flex_algo_info import TopologyFlexAlgoInfo
  from ..models.topology_msd import TopologyMSD
  from ..models.topology_node_scope_attributes_export import TopologyNodeScopeAttributesExport
  from ..models.topology_s_rv_6_node_info import TopologySRv6NodeInfo
  from ..models.topology_srmpls_node_info import TopologySRMPLSNodeInfo





T = TypeVar("T", bound="TopologyNodeExport")



@_attrs_define
class TopologyNodeExport:
    """ 
        Attributes:
            area_id (str):
            asn (int):
            incoming_links (int):
            instance_id (int):
            is_pseudonode (bool):
            key (str):
            last_update (str):
            name (str):
            outgoing_links (int):
            prefix_count (int):
            protocol_id (int):
            router_id (str):
            safe_id (str):
            scopes (list[str]): Scopes lists the IGP scopes of the node (IGPScope.Label), sorted.
            source_peers (list[str] | None): SourcePeers is null for a node only known as the end of a link or the
                owner of a prefix, whose node NLRI has not been received.
            flex_algo (TopologyFlexAlgoInfo | Unset):
            isis_area_addresses (list[str] | Unset): ISISAreaAddresses lists the ISIS area addresses of the node (TLV 1027).
            msd (list[TopologyMSD] | Unset): MSD is the node MSD (TLV 266), absent when not advertised.
            scope_attributes (list[TopologyNodeScopeAttributesExport] | Unset): ScopeAttributes lists the per-scope node
                attributes, sorted by scope.
            sr_mpls (TopologySRMPLSNodeInfo | Unset):
            srv6 (TopologySRv6NodeInfo | Unset):
            te_router_id (str | Unset):
            te_router_id_v6 (str | Unset):
     """

    area_id: str
    asn: int
    incoming_links: int
    instance_id: int
    is_pseudonode: bool
    key: str
    last_update: str
    name: str
    outgoing_links: int
    prefix_count: int
    protocol_id: int
    router_id: str
    safe_id: str
    scopes: list[str]
    source_peers: list[str] | None
    flex_algo: TopologyFlexAlgoInfo | Unset = UNSET
    isis_area_addresses: list[str] | Unset = UNSET
    msd: list[TopologyMSD] | Unset = UNSET
    scope_attributes: list[TopologyNodeScopeAttributesExport] | Unset = UNSET
    sr_mpls: TopologySRMPLSNodeInfo | Unset = UNSET
    srv6: TopologySRv6NodeInfo | Unset = UNSET
    te_router_id: str | Unset = UNSET
    te_router_id_v6: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_flex_algo_info import TopologyFlexAlgoInfo # noqa: PLC0415
        from ..models.topology_msd import TopologyMSD # noqa: PLC0415
        from ..models.topology_node_scope_attributes_export import TopologyNodeScopeAttributesExport # noqa: PLC0415
        from ..models.topology_s_rv_6_node_info import TopologySRv6NodeInfo # noqa: PLC0415
        from ..models.topology_srmpls_node_info import TopologySRMPLSNodeInfo # noqa: PLC0415
        area_id = self.area_id

        asn = self.asn

        incoming_links = self.incoming_links

        instance_id = self.instance_id

        is_pseudonode = self.is_pseudonode

        key = self.key

        last_update = self.last_update

        name = self.name

        outgoing_links = self.outgoing_links

        prefix_count = self.prefix_count

        protocol_id = self.protocol_id

        router_id = self.router_id

        safe_id = self.safe_id

        scopes = self.scopes



        source_peers: list[str] | None
        if isinstance(self.source_peers, list):
            source_peers = self.source_peers


        else:
            source_peers = self.source_peers

        flex_algo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flex_algo, Unset):
            flex_algo = self.flex_algo.to_dict()

        isis_area_addresses: list[str] | Unset = UNSET
        if not isinstance(self.isis_area_addresses, Unset):
            isis_area_addresses = self.isis_area_addresses



        msd: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.msd, Unset):
            msd = []
            for msd_item_data in self.msd:
                msd_item = msd_item_data.to_dict()
                msd.append(msd_item)



        scope_attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scope_attributes, Unset):
            scope_attributes = []
            for scope_attributes_item_data in self.scope_attributes:
                scope_attributes_item = scope_attributes_item_data.to_dict()
                scope_attributes.append(scope_attributes_item)



        sr_mpls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sr_mpls, Unset):
            sr_mpls = self.sr_mpls.to_dict()

        srv6: dict[str, Any] | Unset = UNSET
        if not isinstance(self.srv6, Unset):
            srv6 = self.srv6.to_dict()

        te_router_id = self.te_router_id

        te_router_id_v6 = self.te_router_id_v6


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "area-id": area_id,
            "asn": asn,
            "incoming-links": incoming_links,
            "instance-id": instance_id,
            "is-pseudonode": is_pseudonode,
            "key": key,
            "last-update": last_update,
            "name": name,
            "outgoing-links": outgoing_links,
            "prefix-count": prefix_count,
            "protocol-id": protocol_id,
            "router-id": router_id,
            "safe-id": safe_id,
            "scopes": scopes,
            "source-peers": source_peers,
        })
        if flex_algo is not UNSET:
            field_dict["flex-algo"] = flex_algo
        if isis_area_addresses is not UNSET:
            field_dict["isis-area-addresses"] = isis_area_addresses
        if msd is not UNSET:
            field_dict["msd"] = msd
        if scope_attributes is not UNSET:
            field_dict["scope-attributes"] = scope_attributes
        if sr_mpls is not UNSET:
            field_dict["sr-mpls"] = sr_mpls
        if srv6 is not UNSET:
            field_dict["srv6"] = srv6
        if te_router_id is not UNSET:
            field_dict["te-router-id"] = te_router_id
        if te_router_id_v6 is not UNSET:
            field_dict["te-router-id-v6"] = te_router_id_v6

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_flex_algo_info import TopologyFlexAlgoInfo # noqa: PLC0415
        from ..models.topology_msd import TopologyMSD # noqa: PLC0415
        from ..models.topology_node_scope_attributes_export import TopologyNodeScopeAttributesExport # noqa: PLC0415
        from ..models.topology_s_rv_6_node_info import TopologySRv6NodeInfo # noqa: PLC0415
        from ..models.topology_srmpls_node_info import TopologySRMPLSNodeInfo # noqa: PLC0415
        d = dict(src_dict)
        area_id = d.pop("area-id")

        asn = d.pop("asn")

        incoming_links = d.pop("incoming-links")

        instance_id = d.pop("instance-id")

        is_pseudonode = d.pop("is-pseudonode")

        key = d.pop("key")

        last_update = d.pop("last-update")

        name = d.pop("name")

        outgoing_links = d.pop("outgoing-links")

        prefix_count = d.pop("prefix-count")

        protocol_id = d.pop("protocol-id")

        router_id = d.pop("router-id")

        safe_id = d.pop("safe-id")

        scopes = cast(list[str], d.pop("scopes"))


        def _parse_source_peers(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                source_peers_type_0 = cast(list[str], data)

                return source_peers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        source_peers = _parse_source_peers(d.pop("source-peers"))


        _flex_algo = d.pop("flex-algo", UNSET)
        flex_algo: TopologyFlexAlgoInfo | Unset
        if isinstance(_flex_algo,  Unset):
            flex_algo = UNSET
        else:
            flex_algo = TopologyFlexAlgoInfo.from_dict(_flex_algo)




        isis_area_addresses = cast(list[str], d.pop("isis-area-addresses", UNSET))


        _msd = d.pop("msd", UNSET)
        msd: list[TopologyMSD] | Unset = UNSET
        if _msd is not UNSET:
            msd = []
            for msd_item_data in _msd:
                msd_item = TopologyMSD.from_dict(msd_item_data)



                msd.append(msd_item)


        _scope_attributes = d.pop("scope-attributes", UNSET)
        scope_attributes: list[TopologyNodeScopeAttributesExport] | Unset = UNSET
        if _scope_attributes is not UNSET:
            scope_attributes = []
            for scope_attributes_item_data in _scope_attributes:
                scope_attributes_item = TopologyNodeScopeAttributesExport.from_dict(scope_attributes_item_data)



                scope_attributes.append(scope_attributes_item)


        _sr_mpls = d.pop("sr-mpls", UNSET)
        sr_mpls: TopologySRMPLSNodeInfo | Unset
        if isinstance(_sr_mpls,  Unset):
            sr_mpls = UNSET
        else:
            sr_mpls = TopologySRMPLSNodeInfo.from_dict(_sr_mpls)




        _srv6 = d.pop("srv6", UNSET)
        srv6: TopologySRv6NodeInfo | Unset
        if isinstance(_srv6,  Unset):
            srv6 = UNSET
        else:
            srv6 = TopologySRv6NodeInfo.from_dict(_srv6)




        te_router_id = d.pop("te-router-id", UNSET)

        te_router_id_v6 = d.pop("te-router-id-v6", UNSET)

        topology_node_export = cls(
            area_id=area_id,
            asn=asn,
            incoming_links=incoming_links,
            instance_id=instance_id,
            is_pseudonode=is_pseudonode,
            key=key,
            last_update=last_update,
            name=name,
            outgoing_links=outgoing_links,
            prefix_count=prefix_count,
            protocol_id=protocol_id,
            router_id=router_id,
            safe_id=safe_id,
            scopes=scopes,
            source_peers=source_peers,
            flex_algo=flex_algo,
            isis_area_addresses=isis_area_addresses,
            msd=msd,
            scope_attributes=scope_attributes,
            sr_mpls=sr_mpls,
            srv6=srv6,
            te_router_id=te_router_id,
            te_router_id_v6=te_router_id_v6,
        )


        topology_node_export.additional_properties = d
        return topology_node_export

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
