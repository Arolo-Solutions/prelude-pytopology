from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure





T = TypeVar("T", bound="TopologyEPESRv6SIDExport")



@_attrs_define
class TopologyEPESRv6SIDExport:
    """ 
        Attributes:
            algorithm (int):
            backup (bool):
            endpoint_behavior (int):
            endpoint_behavior_name (str):
            flags (int):
            instance_id (int):
            last_update (str):
            local_asn (int):
            local_bgp_router_id (str):
            peer_asn (int):
            peer_bgp_router_id (str):
            peer_flags (int):
            persistent (bool):
            set_ (bool):
            sid (str):
            source_peers (list[str]):
            weight (int):
            sid_structure (TopologySRv6SIDStructure | Unset):
     """

    algorithm: int
    backup: bool
    endpoint_behavior: int
    endpoint_behavior_name: str
    flags: int
    instance_id: int
    last_update: str
    local_asn: int
    local_bgp_router_id: str
    peer_asn: int
    peer_bgp_router_id: str
    peer_flags: int
    persistent: bool
    set_: bool
    sid: str
    source_peers: list[str]
    weight: int
    sid_structure: TopologySRv6SIDStructure | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        algorithm = self.algorithm

        backup = self.backup

        endpoint_behavior = self.endpoint_behavior

        endpoint_behavior_name = self.endpoint_behavior_name

        flags = self.flags

        instance_id = self.instance_id

        last_update = self.last_update

        local_asn = self.local_asn

        local_bgp_router_id = self.local_bgp_router_id

        peer_asn = self.peer_asn

        peer_bgp_router_id = self.peer_bgp_router_id

        peer_flags = self.peer_flags

        persistent = self.persistent

        set_ = self.set_

        sid = self.sid

        source_peers = self.source_peers



        weight = self.weight

        sid_structure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sid_structure, Unset):
            sid_structure = self.sid_structure.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "backup": backup,
            "endpoint-behavior": endpoint_behavior,
            "endpoint-behavior-name": endpoint_behavior_name,
            "flags": flags,
            "instance-id": instance_id,
            "last-update": last_update,
            "local-asn": local_asn,
            "local-bgp-router-id": local_bgp_router_id,
            "peer-asn": peer_asn,
            "peer-bgp-router-id": peer_bgp_router_id,
            "peer-flags": peer_flags,
            "persistent": persistent,
            "set": set_,
            "sid": sid,
            "source-peers": source_peers,
            "weight": weight,
        })
        if sid_structure is not UNSET:
            field_dict["sid-structure"] = sid_structure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        backup = d.pop("backup")

        endpoint_behavior = d.pop("endpoint-behavior")

        endpoint_behavior_name = d.pop("endpoint-behavior-name")

        flags = d.pop("flags")

        instance_id = d.pop("instance-id")

        last_update = d.pop("last-update")

        local_asn = d.pop("local-asn")

        local_bgp_router_id = d.pop("local-bgp-router-id")

        peer_asn = d.pop("peer-asn")

        peer_bgp_router_id = d.pop("peer-bgp-router-id")

        peer_flags = d.pop("peer-flags")

        persistent = d.pop("persistent")

        set_ = d.pop("set")

        sid = d.pop("sid")

        source_peers = cast(list[str], d.pop("source-peers"))


        weight = d.pop("weight")

        _sid_structure = d.pop("sid-structure", UNSET)
        sid_structure: TopologySRv6SIDStructure | Unset
        if isinstance(_sid_structure,  Unset):
            sid_structure = UNSET
        else:
            sid_structure = TopologySRv6SIDStructure.from_dict(_sid_structure)




        topology_epes_rv_6sid_export = cls(
            algorithm=algorithm,
            backup=backup,
            endpoint_behavior=endpoint_behavior,
            endpoint_behavior_name=endpoint_behavior_name,
            flags=flags,
            instance_id=instance_id,
            last_update=last_update,
            local_asn=local_asn,
            local_bgp_router_id=local_bgp_router_id,
            peer_asn=peer_asn,
            peer_bgp_router_id=peer_bgp_router_id,
            peer_flags=peer_flags,
            persistent=persistent,
            set_=set_,
            sid=sid,
            source_peers=source_peers,
            weight=weight,
            sid_structure=sid_structure,
        )


        topology_epes_rv_6sid_export.additional_properties = d
        return topology_epes_rv_6sid_export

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
