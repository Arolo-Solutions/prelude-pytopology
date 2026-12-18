from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_asla import TopologyASLA
  from ..models.topology_epesid import TopologyEPESID
  from ..models.topology_link_delay import TopologyLinkDelay
  from ..models.topology_link_end_export import TopologyLinkEndExport
  from ..models.topology_link_metric import TopologyLinkMetric
  from ..models.topology_msd import TopologyMSD
  from ..models.topology_s_rv_6_info import TopologySRv6Info





T = TypeVar("T", bound="TopologyInterASLinkExport")



@_attrs_define
class TopologyInterASLinkExport:
    """ 
        Attributes:
            instance_id (int):
            key (str):
            kind (str):
            last_update (str):
            link_local_id (int):
            link_remote_id (int):
            local_asn (int):
            local_bgp_router_id (str):
            metric (TopologyLinkMetric):
            remote_asn (int):
            remote_bgp_router_id (str):
            safe_id (str):
            source_peers (list[str]):
            address_family (str | Unset):
            admin_group (int | Unset):
            affinity_bits (list[int] | Unset):
            asla (list[TopologyASLA] | Unset): ASLA lists every ASLA instance of the link (TLV 1122, RFC 9294, spec
                3.2 P7), in the advertised order.
            bandwidth (float | Unset): Written when advertised, even at 0, with the list of the legacy
                attributes the link advertises, as on the IGP links (LinkExport).
            delay (TopologyLinkDelay | Unset):
            extended_admin_group (list[int] | Unset): ExtendedAdminGroup is the EAG (TLV 1173, RFC 9104, spec 3.2 P6): word
                n
                holds bits 32n to 32n+31. When present it is the link affinity instead
                of AdminGroup (LegacyAffinity).
            legacy_attributes (list[str] | Unset):
            local (TopologyLinkEndExport | Unset):
            local_address (str | Unset):
            local_confederation_member (int | Unset):
            msd (list[TopologyMSD] | Unset): MSD is the link MSD (TLV 267, spec 3.2 P8).
            peer_adj_sid (TopologyEPESID | Unset):
            peer_node_sid (TopologyEPESID | Unset):
            peer_set_sids (list[TopologyEPESID] | Unset):
            remote (TopologyLinkEndExport | Unset):
            remote_address (str | Unset):
            remote_confederation_member (int | Unset):
            reservable_bandwidth (float | Unset):
            reverse_key (str | Unset):
            session_key (str | Unset): SessionKey is the key of the session NLRI of the link (question
                TP3-1); peer-node-sid is then the one of the session when the link
                has none of its own.
            srlgs (list[int] | Unset):
            srv6 (TopologySRv6Info | Unset):
            srv6_peer_node_sids (list[str] | Unset): SRv6PeerNodeSIDs lists the SRv6 BGP Peer Node SIDs of the local ASBR
                towards this peer (values; the SIDs are in the top-level list).
            unreserved_bandwidth (list[float] | Unset):
     """

    instance_id: int
    key: str
    kind: str
    last_update: str
    link_local_id: int
    link_remote_id: int
    local_asn: int
    local_bgp_router_id: str
    metric: TopologyLinkMetric
    remote_asn: int
    remote_bgp_router_id: str
    safe_id: str
    source_peers: list[str]
    address_family: str | Unset = UNSET
    admin_group: int | Unset = UNSET
    affinity_bits: list[int] | Unset = UNSET
    asla: list[TopologyASLA] | Unset = UNSET
    bandwidth: float | Unset = UNSET
    delay: TopologyLinkDelay | Unset = UNSET
    extended_admin_group: list[int] | Unset = UNSET
    legacy_attributes: list[str] | Unset = UNSET
    local: TopologyLinkEndExport | Unset = UNSET
    local_address: str | Unset = UNSET
    local_confederation_member: int | Unset = UNSET
    msd: list[TopologyMSD] | Unset = UNSET
    peer_adj_sid: TopologyEPESID | Unset = UNSET
    peer_node_sid: TopologyEPESID | Unset = UNSET
    peer_set_sids: list[TopologyEPESID] | Unset = UNSET
    remote: TopologyLinkEndExport | Unset = UNSET
    remote_address: str | Unset = UNSET
    remote_confederation_member: int | Unset = UNSET
    reservable_bandwidth: float | Unset = UNSET
    reverse_key: str | Unset = UNSET
    session_key: str | Unset = UNSET
    srlgs: list[int] | Unset = UNSET
    srv6: TopologySRv6Info | Unset = UNSET
    srv6_peer_node_sids: list[str] | Unset = UNSET
    unreserved_bandwidth: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_asla import TopologyASLA # noqa: PLC0415
        from ..models.topology_epesid import TopologyEPESID # noqa: PLC0415
        from ..models.topology_link_delay import TopologyLinkDelay # noqa: PLC0415
        from ..models.topology_link_end_export import TopologyLinkEndExport # noqa: PLC0415
        from ..models.topology_link_metric import TopologyLinkMetric # noqa: PLC0415
        from ..models.topology_msd import TopologyMSD # noqa: PLC0415
        from ..models.topology_s_rv_6_info import TopologySRv6Info # noqa: PLC0415
        instance_id = self.instance_id

        key = self.key

        kind = self.kind

        last_update = self.last_update

        link_local_id = self.link_local_id

        link_remote_id = self.link_remote_id

        local_asn = self.local_asn

        local_bgp_router_id = self.local_bgp_router_id

        metric = self.metric.to_dict()

        remote_asn = self.remote_asn

        remote_bgp_router_id = self.remote_bgp_router_id

        safe_id = self.safe_id

        source_peers = self.source_peers



        address_family = self.address_family

        admin_group = self.admin_group

        affinity_bits: list[int] | Unset = UNSET
        if not isinstance(self.affinity_bits, Unset):
            affinity_bits = self.affinity_bits



        asla: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.asla, Unset):
            asla = []
            for asla_item_data in self.asla:
                asla_item = asla_item_data.to_dict()
                asla.append(asla_item)



        bandwidth = self.bandwidth

        delay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.delay, Unset):
            delay = self.delay.to_dict()

        extended_admin_group: list[int] | Unset = UNSET
        if not isinstance(self.extended_admin_group, Unset):
            extended_admin_group = self.extended_admin_group



        legacy_attributes: list[str] | Unset = UNSET
        if not isinstance(self.legacy_attributes, Unset):
            legacy_attributes = self.legacy_attributes



        local: dict[str, Any] | Unset = UNSET
        if not isinstance(self.local, Unset):
            local = self.local.to_dict()

        local_address = self.local_address

        local_confederation_member = self.local_confederation_member

        msd: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.msd, Unset):
            msd = []
            for msd_item_data in self.msd:
                msd_item = msd_item_data.to_dict()
                msd.append(msd_item)



        peer_adj_sid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.peer_adj_sid, Unset):
            peer_adj_sid = self.peer_adj_sid.to_dict()

        peer_node_sid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.peer_node_sid, Unset):
            peer_node_sid = self.peer_node_sid.to_dict()

        peer_set_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.peer_set_sids, Unset):
            peer_set_sids = []
            for peer_set_sids_item_data in self.peer_set_sids:
                peer_set_sids_item = peer_set_sids_item_data.to_dict()
                peer_set_sids.append(peer_set_sids_item)



        remote: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remote, Unset):
            remote = self.remote.to_dict()

        remote_address = self.remote_address

        remote_confederation_member = self.remote_confederation_member

        reservable_bandwidth = self.reservable_bandwidth

        reverse_key = self.reverse_key

        session_key = self.session_key

        srlgs: list[int] | Unset = UNSET
        if not isinstance(self.srlgs, Unset):
            srlgs = self.srlgs



        srv6: dict[str, Any] | Unset = UNSET
        if not isinstance(self.srv6, Unset):
            srv6 = self.srv6.to_dict()

        srv6_peer_node_sids: list[str] | Unset = UNSET
        if not isinstance(self.srv6_peer_node_sids, Unset):
            srv6_peer_node_sids = self.srv6_peer_node_sids



        unreserved_bandwidth: list[float] | Unset = UNSET
        if not isinstance(self.unreserved_bandwidth, Unset):
            unreserved_bandwidth = self.unreserved_bandwidth




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "instance-id": instance_id,
            "key": key,
            "kind": kind,
            "last-update": last_update,
            "link-local-id": link_local_id,
            "link-remote-id": link_remote_id,
            "local-asn": local_asn,
            "local-bgp-router-id": local_bgp_router_id,
            "metric": metric,
            "remote-asn": remote_asn,
            "remote-bgp-router-id": remote_bgp_router_id,
            "safe-id": safe_id,
            "source-peers": source_peers,
        })
        if address_family is not UNSET:
            field_dict["address-family"] = address_family
        if admin_group is not UNSET:
            field_dict["admin-group"] = admin_group
        if affinity_bits is not UNSET:
            field_dict["affinity-bits"] = affinity_bits
        if asla is not UNSET:
            field_dict["asla"] = asla
        if bandwidth is not UNSET:
            field_dict["bandwidth"] = bandwidth
        if delay is not UNSET:
            field_dict["delay"] = delay
        if extended_admin_group is not UNSET:
            field_dict["extended-admin-group"] = extended_admin_group
        if legacy_attributes is not UNSET:
            field_dict["legacy-attributes"] = legacy_attributes
        if local is not UNSET:
            field_dict["local"] = local
        if local_address is not UNSET:
            field_dict["local-address"] = local_address
        if local_confederation_member is not UNSET:
            field_dict["local-confederation-member"] = local_confederation_member
        if msd is not UNSET:
            field_dict["msd"] = msd
        if peer_adj_sid is not UNSET:
            field_dict["peer-adj-sid"] = peer_adj_sid
        if peer_node_sid is not UNSET:
            field_dict["peer-node-sid"] = peer_node_sid
        if peer_set_sids is not UNSET:
            field_dict["peer-set-sids"] = peer_set_sids
        if remote is not UNSET:
            field_dict["remote"] = remote
        if remote_address is not UNSET:
            field_dict["remote-address"] = remote_address
        if remote_confederation_member is not UNSET:
            field_dict["remote-confederation-member"] = remote_confederation_member
        if reservable_bandwidth is not UNSET:
            field_dict["reservable-bandwidth"] = reservable_bandwidth
        if reverse_key is not UNSET:
            field_dict["reverse-key"] = reverse_key
        if session_key is not UNSET:
            field_dict["session-key"] = session_key
        if srlgs is not UNSET:
            field_dict["srlgs"] = srlgs
        if srv6 is not UNSET:
            field_dict["srv6"] = srv6
        if srv6_peer_node_sids is not UNSET:
            field_dict["srv6-peer-node-sids"] = srv6_peer_node_sids
        if unreserved_bandwidth is not UNSET:
            field_dict["unreserved-bandwidth"] = unreserved_bandwidth

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_asla import TopologyASLA # noqa: PLC0415
        from ..models.topology_epesid import TopologyEPESID # noqa: PLC0415
        from ..models.topology_link_delay import TopologyLinkDelay # noqa: PLC0415
        from ..models.topology_link_end_export import TopologyLinkEndExport # noqa: PLC0415
        from ..models.topology_link_metric import TopologyLinkMetric # noqa: PLC0415
        from ..models.topology_msd import TopologyMSD # noqa: PLC0415
        from ..models.topology_s_rv_6_info import TopologySRv6Info # noqa: PLC0415
        d = dict(src_dict)
        instance_id = d.pop("instance-id")

        key = d.pop("key")

        kind = d.pop("kind")

        last_update = d.pop("last-update")

        link_local_id = d.pop("link-local-id")

        link_remote_id = d.pop("link-remote-id")

        local_asn = d.pop("local-asn")

        local_bgp_router_id = d.pop("local-bgp-router-id")

        metric = TopologyLinkMetric.from_dict(d.pop("metric"))




        remote_asn = d.pop("remote-asn")

        remote_bgp_router_id = d.pop("remote-bgp-router-id")

        safe_id = d.pop("safe-id")

        source_peers = cast(list[str], d.pop("source-peers"))


        address_family = d.pop("address-family", UNSET)

        admin_group = d.pop("admin-group", UNSET)

        affinity_bits = cast(list[int], d.pop("affinity-bits", UNSET))


        _asla = d.pop("asla", UNSET)
        asla: list[TopologyASLA] | Unset = UNSET
        if _asla is not UNSET:
            asla = []
            for asla_item_data in _asla:
                asla_item = TopologyASLA.from_dict(asla_item_data)



                asla.append(asla_item)


        bandwidth = d.pop("bandwidth", UNSET)

        _delay = d.pop("delay", UNSET)
        delay: TopologyLinkDelay | Unset
        if isinstance(_delay,  Unset):
            delay = UNSET
        else:
            delay = TopologyLinkDelay.from_dict(_delay)




        extended_admin_group = cast(list[int], d.pop("extended-admin-group", UNSET))


        legacy_attributes = cast(list[str], d.pop("legacy-attributes", UNSET))


        _local = d.pop("local", UNSET)
        local: TopologyLinkEndExport | Unset
        if isinstance(_local,  Unset):
            local = UNSET
        else:
            local = TopologyLinkEndExport.from_dict(_local)




        local_address = d.pop("local-address", UNSET)

        local_confederation_member = d.pop("local-confederation-member", UNSET)

        _msd = d.pop("msd", UNSET)
        msd: list[TopologyMSD] | Unset = UNSET
        if _msd is not UNSET:
            msd = []
            for msd_item_data in _msd:
                msd_item = TopologyMSD.from_dict(msd_item_data)



                msd.append(msd_item)


        _peer_adj_sid = d.pop("peer-adj-sid", UNSET)
        peer_adj_sid: TopologyEPESID | Unset
        if isinstance(_peer_adj_sid,  Unset):
            peer_adj_sid = UNSET
        else:
            peer_adj_sid = TopologyEPESID.from_dict(_peer_adj_sid)




        _peer_node_sid = d.pop("peer-node-sid", UNSET)
        peer_node_sid: TopologyEPESID | Unset
        if isinstance(_peer_node_sid,  Unset):
            peer_node_sid = UNSET
        else:
            peer_node_sid = TopologyEPESID.from_dict(_peer_node_sid)




        _peer_set_sids = d.pop("peer-set-sids", UNSET)
        peer_set_sids: list[TopologyEPESID] | Unset = UNSET
        if _peer_set_sids is not UNSET:
            peer_set_sids = []
            for peer_set_sids_item_data in _peer_set_sids:
                peer_set_sids_item = TopologyEPESID.from_dict(peer_set_sids_item_data)



                peer_set_sids.append(peer_set_sids_item)


        _remote = d.pop("remote", UNSET)
        remote: TopologyLinkEndExport | Unset
        if isinstance(_remote,  Unset):
            remote = UNSET
        else:
            remote = TopologyLinkEndExport.from_dict(_remote)




        remote_address = d.pop("remote-address", UNSET)

        remote_confederation_member = d.pop("remote-confederation-member", UNSET)

        reservable_bandwidth = d.pop("reservable-bandwidth", UNSET)

        reverse_key = d.pop("reverse-key", UNSET)

        session_key = d.pop("session-key", UNSET)

        srlgs = cast(list[int], d.pop("srlgs", UNSET))


        _srv6 = d.pop("srv6", UNSET)
        srv6: TopologySRv6Info | Unset
        if isinstance(_srv6,  Unset):
            srv6 = UNSET
        else:
            srv6 = TopologySRv6Info.from_dict(_srv6)




        srv6_peer_node_sids = cast(list[str], d.pop("srv6-peer-node-sids", UNSET))


        unreserved_bandwidth = cast(list[float], d.pop("unreserved-bandwidth", UNSET))


        topology_inter_as_link_export = cls(
            instance_id=instance_id,
            key=key,
            kind=kind,
            last_update=last_update,
            link_local_id=link_local_id,
            link_remote_id=link_remote_id,
            local_asn=local_asn,
            local_bgp_router_id=local_bgp_router_id,
            metric=metric,
            remote_asn=remote_asn,
            remote_bgp_router_id=remote_bgp_router_id,
            safe_id=safe_id,
            source_peers=source_peers,
            address_family=address_family,
            admin_group=admin_group,
            affinity_bits=affinity_bits,
            asla=asla,
            bandwidth=bandwidth,
            delay=delay,
            extended_admin_group=extended_admin_group,
            legacy_attributes=legacy_attributes,
            local=local,
            local_address=local_address,
            local_confederation_member=local_confederation_member,
            msd=msd,
            peer_adj_sid=peer_adj_sid,
            peer_node_sid=peer_node_sid,
            peer_set_sids=peer_set_sids,
            remote=remote,
            remote_address=remote_address,
            remote_confederation_member=remote_confederation_member,
            reservable_bandwidth=reservable_bandwidth,
            reverse_key=reverse_key,
            session_key=session_key,
            srlgs=srlgs,
            srv6=srv6,
            srv6_peer_node_sids=srv6_peer_node_sids,
            unreserved_bandwidth=unreserved_bandwidth,
        )


        topology_inter_as_link_export.additional_properties = d
        return topology_inter_as_link_export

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
