from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_flex_algo_prefix_metric import TopologyFlexAlgoPrefixMetric
  from ..models.topology_prefix_attribute_flags import TopologyPrefixAttributeFlags
  from ..models.topology_prefix_igp_flags import TopologyPrefixIGPFlags
  from ..models.topology_prefix_s_rv_6_locator import TopologyPrefixSRv6Locator
  from ..models.topology_s_rv_6_locator_info import TopologySRv6LocatorInfo
  from ..models.topology_srmpls_prefix_info import TopologySRMPLSPrefixInfo





T = TypeVar("T", bound="TopologyPrefixExport")



@_attrs_define
class TopologyPrefixExport:
    """ 
        Attributes:
            instance_id (int):
            ip_version (int):
            key (str):
            last_update (str):
            node_key (str):
            prefix (str):
            prefix_length (int):
            safe_id (str):
            source_peers (list[str] | None):
            flex_algo_prefix_metrics (list[TopologyFlexAlgoPrefixMetric] | Unset): FlexAlgoPrefixMetrics lists the FAPM of
                the prefix (TLV 1044, RFC 9351),
                one per algorithm.
            igp_flags (TopologyPrefixIGPFlags | Unset):
            metric (int | Unset): Metric is the prefix metric (TLV 1155, spec 3.1 P4), absent from the
                JSON when the prefix has none (0 is a metric).
            multi_topology_id (int | Unset): MultiTopologyID is the MT-ID of the prefix (TLV 263), absent for MT 0.
            ospf_route_type (int | Unset):
            prefix_attribute_flags (TopologyPrefixAttributeFlags | Unset):
            scope (str | Unset): Scope is the IGP scope of the prefix (IGPScope.Label).
            source_router_id (str | Unset): SourceRouterID is TLV 1171 (RFC 9085 2.3.3), IPv4 or IPv6, "" when
                absent.
            sr_mpls (TopologySRMPLSPrefixInfo | Unset):
            srv6 (TopologySRv6LocatorInfo | Unset):
            srv6_locators (list[TopologyPrefixSRv6Locator] | Unset): SRv6Locators lists the SRv6 locator TLVs of the prefix
                (TLV 1162, RFC
                9514 5.1), one per algorithm: the prefix is then a locator
                reachability entry, leaked locators and summaries included.
     """

    instance_id: int
    ip_version: int
    key: str
    last_update: str
    node_key: str
    prefix: str
    prefix_length: int
    safe_id: str
    source_peers: list[str] | None
    flex_algo_prefix_metrics: list[TopologyFlexAlgoPrefixMetric] | Unset = UNSET
    igp_flags: TopologyPrefixIGPFlags | Unset = UNSET
    metric: int | Unset = UNSET
    multi_topology_id: int | Unset = UNSET
    ospf_route_type: int | Unset = UNSET
    prefix_attribute_flags: TopologyPrefixAttributeFlags | Unset = UNSET
    scope: str | Unset = UNSET
    source_router_id: str | Unset = UNSET
    sr_mpls: TopologySRMPLSPrefixInfo | Unset = UNSET
    srv6: TopologySRv6LocatorInfo | Unset = UNSET
    srv6_locators: list[TopologyPrefixSRv6Locator] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_flex_algo_prefix_metric import TopologyFlexAlgoPrefixMetric # noqa: PLC0415
        from ..models.topology_prefix_attribute_flags import TopologyPrefixAttributeFlags # noqa: PLC0415
        from ..models.topology_prefix_igp_flags import TopologyPrefixIGPFlags # noqa: PLC0415
        from ..models.topology_prefix_s_rv_6_locator import TopologyPrefixSRv6Locator # noqa: PLC0415
        from ..models.topology_s_rv_6_locator_info import TopologySRv6LocatorInfo # noqa: PLC0415
        from ..models.topology_srmpls_prefix_info import TopologySRMPLSPrefixInfo # noqa: PLC0415
        instance_id = self.instance_id

        ip_version = self.ip_version

        key = self.key

        last_update = self.last_update

        node_key = self.node_key

        prefix = self.prefix

        prefix_length = self.prefix_length

        safe_id = self.safe_id

        source_peers: list[str] | None
        if isinstance(self.source_peers, list):
            source_peers = self.source_peers


        else:
            source_peers = self.source_peers

        flex_algo_prefix_metrics: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.flex_algo_prefix_metrics, Unset):
            flex_algo_prefix_metrics = []
            for flex_algo_prefix_metrics_item_data in self.flex_algo_prefix_metrics:
                flex_algo_prefix_metrics_item = flex_algo_prefix_metrics_item_data.to_dict()
                flex_algo_prefix_metrics.append(flex_algo_prefix_metrics_item)



        igp_flags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.igp_flags, Unset):
            igp_flags = self.igp_flags.to_dict()

        metric = self.metric

        multi_topology_id = self.multi_topology_id

        ospf_route_type = self.ospf_route_type

        prefix_attribute_flags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prefix_attribute_flags, Unset):
            prefix_attribute_flags = self.prefix_attribute_flags.to_dict()

        scope = self.scope

        source_router_id = self.source_router_id

        sr_mpls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sr_mpls, Unset):
            sr_mpls = self.sr_mpls.to_dict()

        srv6: dict[str, Any] | Unset = UNSET
        if not isinstance(self.srv6, Unset):
            srv6 = self.srv6.to_dict()

        srv6_locators: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.srv6_locators, Unset):
            srv6_locators = []
            for srv6_locators_item_data in self.srv6_locators:
                srv6_locators_item = srv6_locators_item_data.to_dict()
                srv6_locators.append(srv6_locators_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "instance-id": instance_id,
            "ip-version": ip_version,
            "key": key,
            "last-update": last_update,
            "node-key": node_key,
            "prefix": prefix,
            "prefix-length": prefix_length,
            "safe-id": safe_id,
            "source-peers": source_peers,
        })
        if flex_algo_prefix_metrics is not UNSET:
            field_dict["flex-algo-prefix-metrics"] = flex_algo_prefix_metrics
        if igp_flags is not UNSET:
            field_dict["igp-flags"] = igp_flags
        if metric is not UNSET:
            field_dict["metric"] = metric
        if multi_topology_id is not UNSET:
            field_dict["multi-topology-id"] = multi_topology_id
        if ospf_route_type is not UNSET:
            field_dict["ospf-route-type"] = ospf_route_type
        if prefix_attribute_flags is not UNSET:
            field_dict["prefix-attribute-flags"] = prefix_attribute_flags
        if scope is not UNSET:
            field_dict["scope"] = scope
        if source_router_id is not UNSET:
            field_dict["source-router-id"] = source_router_id
        if sr_mpls is not UNSET:
            field_dict["sr-mpls"] = sr_mpls
        if srv6 is not UNSET:
            field_dict["srv6"] = srv6
        if srv6_locators is not UNSET:
            field_dict["srv6-locators"] = srv6_locators

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_flex_algo_prefix_metric import TopologyFlexAlgoPrefixMetric # noqa: PLC0415
        from ..models.topology_prefix_attribute_flags import TopologyPrefixAttributeFlags # noqa: PLC0415
        from ..models.topology_prefix_igp_flags import TopologyPrefixIGPFlags # noqa: PLC0415
        from ..models.topology_prefix_s_rv_6_locator import TopologyPrefixSRv6Locator # noqa: PLC0415
        from ..models.topology_s_rv_6_locator_info import TopologySRv6LocatorInfo # noqa: PLC0415
        from ..models.topology_srmpls_prefix_info import TopologySRMPLSPrefixInfo # noqa: PLC0415
        d = dict(src_dict)
        instance_id = d.pop("instance-id")

        ip_version = d.pop("ip-version")

        key = d.pop("key")

        last_update = d.pop("last-update")

        node_key = d.pop("node-key")

        prefix = d.pop("prefix")

        prefix_length = d.pop("prefix-length")

        safe_id = d.pop("safe-id")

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


        _flex_algo_prefix_metrics = d.pop("flex-algo-prefix-metrics", UNSET)
        flex_algo_prefix_metrics: list[TopologyFlexAlgoPrefixMetric] | Unset = UNSET
        if _flex_algo_prefix_metrics is not UNSET:
            flex_algo_prefix_metrics = []
            for flex_algo_prefix_metrics_item_data in _flex_algo_prefix_metrics:
                flex_algo_prefix_metrics_item = TopologyFlexAlgoPrefixMetric.from_dict(flex_algo_prefix_metrics_item_data)



                flex_algo_prefix_metrics.append(flex_algo_prefix_metrics_item)


        _igp_flags = d.pop("igp-flags", UNSET)
        igp_flags: TopologyPrefixIGPFlags | Unset
        if isinstance(_igp_flags,  Unset):
            igp_flags = UNSET
        else:
            igp_flags = TopologyPrefixIGPFlags.from_dict(_igp_flags)




        metric = d.pop("metric", UNSET)

        multi_topology_id = d.pop("multi-topology-id", UNSET)

        ospf_route_type = d.pop("ospf-route-type", UNSET)

        _prefix_attribute_flags = d.pop("prefix-attribute-flags", UNSET)
        prefix_attribute_flags: TopologyPrefixAttributeFlags | Unset
        if isinstance(_prefix_attribute_flags,  Unset):
            prefix_attribute_flags = UNSET
        else:
            prefix_attribute_flags = TopologyPrefixAttributeFlags.from_dict(_prefix_attribute_flags)




        scope = d.pop("scope", UNSET)

        source_router_id = d.pop("source-router-id", UNSET)

        _sr_mpls = d.pop("sr-mpls", UNSET)
        sr_mpls: TopologySRMPLSPrefixInfo | Unset
        if isinstance(_sr_mpls,  Unset):
            sr_mpls = UNSET
        else:
            sr_mpls = TopologySRMPLSPrefixInfo.from_dict(_sr_mpls)




        _srv6 = d.pop("srv6", UNSET)
        srv6: TopologySRv6LocatorInfo | Unset
        if isinstance(_srv6,  Unset):
            srv6 = UNSET
        else:
            srv6 = TopologySRv6LocatorInfo.from_dict(_srv6)




        _srv6_locators = d.pop("srv6-locators", UNSET)
        srv6_locators: list[TopologyPrefixSRv6Locator] | Unset = UNSET
        if _srv6_locators is not UNSET:
            srv6_locators = []
            for srv6_locators_item_data in _srv6_locators:
                srv6_locators_item = TopologyPrefixSRv6Locator.from_dict(srv6_locators_item_data)



                srv6_locators.append(srv6_locators_item)


        topology_prefix_export = cls(
            instance_id=instance_id,
            ip_version=ip_version,
            key=key,
            last_update=last_update,
            node_key=node_key,
            prefix=prefix,
            prefix_length=prefix_length,
            safe_id=safe_id,
            source_peers=source_peers,
            flex_algo_prefix_metrics=flex_algo_prefix_metrics,
            igp_flags=igp_flags,
            metric=metric,
            multi_topology_id=multi_topology_id,
            ospf_route_type=ospf_route_type,
            prefix_attribute_flags=prefix_attribute_flags,
            scope=scope,
            source_router_id=source_router_id,
            sr_mpls=sr_mpls,
            srv6=srv6,
            srv6_locators=srv6_locators,
        )


        topology_prefix_export.additional_properties = d
        return topology_prefix_export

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
