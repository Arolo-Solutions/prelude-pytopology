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
  from ..models.topology_link_delay import TopologyLinkDelay
  from ..models.topology_link_metric import TopologyLinkMetric
  from ..models.topology_msd import TopologyMSD
  from ..models.topology_s_rv_6_info import TopologySRv6Info
  from ..models.topology_srmpls_info import TopologySRMPLSInfo





T = TypeVar("T", bound="TopologyLinkExport")



@_attrs_define
class TopologyLinkExport:
    """ 
        Attributes:
            instance_id (int):
            key (str):
            last_update (str):
            link_local_id (int):
            link_remote_id (int):
            link_type (int):
            local_node_key (str):
            metric (TopologyLinkMetric):
            protocol_id (int):
            remote_node_key (str):
            safe_id (str):
            source_peers (list[str]):
            address_family (str | Unset):
            admin_group (int | Unset):
            affinity_bits (list[int] | Unset):
            asla (list[TopologyASLA] | Unset): ASLA lists every ASLA instance of the link (TLV 1122, RFC 9294, spec
                3.2 P7), in the advertised order.
            bandwidth (float | Unset): The bandwidths (kbps) and the admin group are written when the link
                advertises them, even at 0. LegacyAttributes lists the legacy
                attributes the link advertises (the metric and delay members are
                written at 0 when absent): absent from an export older than TP4,
                whose import reads 0 as absent (question TP4-1).
            delay (TopologyLinkDelay | Unset):
            extended_admin_group (list[int] | Unset): ExtendedAdminGroup is the EAG (TLV 1173, RFC 9104, spec 3.2 P6): word
                n
                holds bits 32n to 32n+31. When present it is the link affinity instead
                of AdminGroup (LegacyAffinity).
            legacy_attributes (list[str] | Unset):
            local_address (str | Unset):
            local_ipv4_address (str | Unset):
            local_ipv6_address (str | Unset):
            msd (list[TopologyMSD] | Unset): MSD is the link MSD (TLV 267, spec 3.2 P8).
            multi_topology_id (int | Unset): MultiTopologyID is the MT-ID of the link (TLV 263), absent for MT 0.
            remote_address (str | Unset):
            remote_ipv4_address (str | Unset):
            remote_ipv6_address (str | Unset):
            reservable_bandwidth (float | Unset):
            scope (str | Unset): Scope is the IGP scope of the link (IGPScope.Label).
            sr_mpls (TopologySRMPLSInfo | Unset):
            srlgs (list[int] | Unset):
            srv6 (TopologySRv6Info | Unset):
            unreserved_bandwidth (list[float] | Unset):
     """

    instance_id: int
    key: str
    last_update: str
    link_local_id: int
    link_remote_id: int
    link_type: int
    local_node_key: str
    metric: TopologyLinkMetric
    protocol_id: int
    remote_node_key: str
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
    local_address: str | Unset = UNSET
    local_ipv4_address: str | Unset = UNSET
    local_ipv6_address: str | Unset = UNSET
    msd: list[TopologyMSD] | Unset = UNSET
    multi_topology_id: int | Unset = UNSET
    remote_address: str | Unset = UNSET
    remote_ipv4_address: str | Unset = UNSET
    remote_ipv6_address: str | Unset = UNSET
    reservable_bandwidth: float | Unset = UNSET
    scope: str | Unset = UNSET
    sr_mpls: TopologySRMPLSInfo | Unset = UNSET
    srlgs: list[int] | Unset = UNSET
    srv6: TopologySRv6Info | Unset = UNSET
    unreserved_bandwidth: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_asla import TopologyASLA # noqa: PLC0415
        from ..models.topology_link_delay import TopologyLinkDelay # noqa: PLC0415
        from ..models.topology_link_metric import TopologyLinkMetric # noqa: PLC0415
        from ..models.topology_msd import TopologyMSD # noqa: PLC0415
        from ..models.topology_s_rv_6_info import TopologySRv6Info # noqa: PLC0415
        from ..models.topology_srmpls_info import TopologySRMPLSInfo # noqa: PLC0415
        instance_id = self.instance_id

        key = self.key

        last_update = self.last_update

        link_local_id = self.link_local_id

        link_remote_id = self.link_remote_id

        link_type = self.link_type

        local_node_key = self.local_node_key

        metric = self.metric.to_dict()

        protocol_id = self.protocol_id

        remote_node_key = self.remote_node_key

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



        local_address = self.local_address

        local_ipv4_address = self.local_ipv4_address

        local_ipv6_address = self.local_ipv6_address

        msd: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.msd, Unset):
            msd = []
            for msd_item_data in self.msd:
                msd_item = msd_item_data.to_dict()
                msd.append(msd_item)



        multi_topology_id = self.multi_topology_id

        remote_address = self.remote_address

        remote_ipv4_address = self.remote_ipv4_address

        remote_ipv6_address = self.remote_ipv6_address

        reservable_bandwidth = self.reservable_bandwidth

        scope = self.scope

        sr_mpls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sr_mpls, Unset):
            sr_mpls = self.sr_mpls.to_dict()

        srlgs: list[int] | Unset = UNSET
        if not isinstance(self.srlgs, Unset):
            srlgs = self.srlgs



        srv6: dict[str, Any] | Unset = UNSET
        if not isinstance(self.srv6, Unset):
            srv6 = self.srv6.to_dict()

        unreserved_bandwidth: list[float] | Unset = UNSET
        if not isinstance(self.unreserved_bandwidth, Unset):
            unreserved_bandwidth = self.unreserved_bandwidth




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "instance-id": instance_id,
            "key": key,
            "last-update": last_update,
            "link-local-id": link_local_id,
            "link-remote-id": link_remote_id,
            "link-type": link_type,
            "local-node-key": local_node_key,
            "metric": metric,
            "protocol-id": protocol_id,
            "remote-node-key": remote_node_key,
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
        if local_address is not UNSET:
            field_dict["local-address"] = local_address
        if local_ipv4_address is not UNSET:
            field_dict["local-ipv4-address"] = local_ipv4_address
        if local_ipv6_address is not UNSET:
            field_dict["local-ipv6-address"] = local_ipv6_address
        if msd is not UNSET:
            field_dict["msd"] = msd
        if multi_topology_id is not UNSET:
            field_dict["multi-topology-id"] = multi_topology_id
        if remote_address is not UNSET:
            field_dict["remote-address"] = remote_address
        if remote_ipv4_address is not UNSET:
            field_dict["remote-ipv4-address"] = remote_ipv4_address
        if remote_ipv6_address is not UNSET:
            field_dict["remote-ipv6-address"] = remote_ipv6_address
        if reservable_bandwidth is not UNSET:
            field_dict["reservable-bandwidth"] = reservable_bandwidth
        if scope is not UNSET:
            field_dict["scope"] = scope
        if sr_mpls is not UNSET:
            field_dict["sr-mpls"] = sr_mpls
        if srlgs is not UNSET:
            field_dict["srlgs"] = srlgs
        if srv6 is not UNSET:
            field_dict["srv6"] = srv6
        if unreserved_bandwidth is not UNSET:
            field_dict["unreserved-bandwidth"] = unreserved_bandwidth

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_asla import TopologyASLA # noqa: PLC0415
        from ..models.topology_link_delay import TopologyLinkDelay # noqa: PLC0415
        from ..models.topology_link_metric import TopologyLinkMetric # noqa: PLC0415
        from ..models.topology_msd import TopologyMSD # noqa: PLC0415
        from ..models.topology_s_rv_6_info import TopologySRv6Info # noqa: PLC0415
        from ..models.topology_srmpls_info import TopologySRMPLSInfo # noqa: PLC0415
        d = dict(src_dict)
        instance_id = d.pop("instance-id")

        key = d.pop("key")

        last_update = d.pop("last-update")

        link_local_id = d.pop("link-local-id")

        link_remote_id = d.pop("link-remote-id")

        link_type = d.pop("link-type")

        local_node_key = d.pop("local-node-key")

        metric = TopologyLinkMetric.from_dict(d.pop("metric"))




        protocol_id = d.pop("protocol-id")

        remote_node_key = d.pop("remote-node-key")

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


        local_address = d.pop("local-address", UNSET)

        local_ipv4_address = d.pop("local-ipv4-address", UNSET)

        local_ipv6_address = d.pop("local-ipv6-address", UNSET)

        _msd = d.pop("msd", UNSET)
        msd: list[TopologyMSD] | Unset = UNSET
        if _msd is not UNSET:
            msd = []
            for msd_item_data in _msd:
                msd_item = TopologyMSD.from_dict(msd_item_data)



                msd.append(msd_item)


        multi_topology_id = d.pop("multi-topology-id", UNSET)

        remote_address = d.pop("remote-address", UNSET)

        remote_ipv4_address = d.pop("remote-ipv4-address", UNSET)

        remote_ipv6_address = d.pop("remote-ipv6-address", UNSET)

        reservable_bandwidth = d.pop("reservable-bandwidth", UNSET)

        scope = d.pop("scope", UNSET)

        _sr_mpls = d.pop("sr-mpls", UNSET)
        sr_mpls: TopologySRMPLSInfo | Unset
        if isinstance(_sr_mpls,  Unset):
            sr_mpls = UNSET
        else:
            sr_mpls = TopologySRMPLSInfo.from_dict(_sr_mpls)




        srlgs = cast(list[int], d.pop("srlgs", UNSET))


        _srv6 = d.pop("srv6", UNSET)
        srv6: TopologySRv6Info | Unset
        if isinstance(_srv6,  Unset):
            srv6 = UNSET
        else:
            srv6 = TopologySRv6Info.from_dict(_srv6)




        unreserved_bandwidth = cast(list[float], d.pop("unreserved-bandwidth", UNSET))


        topology_link_export = cls(
            instance_id=instance_id,
            key=key,
            last_update=last_update,
            link_local_id=link_local_id,
            link_remote_id=link_remote_id,
            link_type=link_type,
            local_node_key=local_node_key,
            metric=metric,
            protocol_id=protocol_id,
            remote_node_key=remote_node_key,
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
            local_address=local_address,
            local_ipv4_address=local_ipv4_address,
            local_ipv6_address=local_ipv6_address,
            msd=msd,
            multi_topology_id=multi_topology_id,
            remote_address=remote_address,
            remote_ipv4_address=remote_ipv4_address,
            remote_ipv6_address=remote_ipv6_address,
            reservable_bandwidth=reservable_bandwidth,
            scope=scope,
            sr_mpls=sr_mpls,
            srlgs=srlgs,
            srv6=srv6,
            unreserved_bandwidth=unreserved_bandwidth,
        )


        topology_link_export.additional_properties = d
        return topology_link_export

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
