from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_sr_adjacency_sid import TopologySRAdjacencySID
  from ..models.topology_srlan_adjacency_sid import TopologySRLANAdjacencySID





T = TypeVar("T", bound="TopologySRMPLSInfo")



@_attrs_define
class TopologySRMPLSInfo:
    """ 
        Attributes:
            adjacency_sids (list[TopologySRAdjacencySID] | Unset):
            lan_adjacency_sids (list[TopologySRLANAdjacencySID] | Unset): LANAdjacencySIDs are the LAN Adj-SIDs per LAN
                neighbor (TLV 1100, P11).
     """

    adjacency_sids: list[TopologySRAdjacencySID] | Unset = UNSET
    lan_adjacency_sids: list[TopologySRLANAdjacencySID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_sr_adjacency_sid import TopologySRAdjacencySID # noqa: PLC0415
        from ..models.topology_srlan_adjacency_sid import TopologySRLANAdjacencySID # noqa: PLC0415
        adjacency_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adjacency_sids, Unset):
            adjacency_sids = []
            for adjacency_sids_item_data in self.adjacency_sids:
                adjacency_sids_item = adjacency_sids_item_data.to_dict()
                adjacency_sids.append(adjacency_sids_item)



        lan_adjacency_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lan_adjacency_sids, Unset):
            lan_adjacency_sids = []
            for lan_adjacency_sids_item_data in self.lan_adjacency_sids:
                lan_adjacency_sids_item = lan_adjacency_sids_item_data.to_dict()
                lan_adjacency_sids.append(lan_adjacency_sids_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if adjacency_sids is not UNSET:
            field_dict["adjacency-sids"] = adjacency_sids
        if lan_adjacency_sids is not UNSET:
            field_dict["lan-adjacency-sids"] = lan_adjacency_sids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_sr_adjacency_sid import TopologySRAdjacencySID # noqa: PLC0415
        from ..models.topology_srlan_adjacency_sid import TopologySRLANAdjacencySID # noqa: PLC0415
        d = dict(src_dict)
        _adjacency_sids = d.pop("adjacency-sids", UNSET)
        adjacency_sids: list[TopologySRAdjacencySID] | Unset = UNSET
        if _adjacency_sids is not UNSET:
            adjacency_sids = []
            for adjacency_sids_item_data in _adjacency_sids:
                adjacency_sids_item = TopologySRAdjacencySID.from_dict(adjacency_sids_item_data)



                adjacency_sids.append(adjacency_sids_item)


        _lan_adjacency_sids = d.pop("lan-adjacency-sids", UNSET)
        lan_adjacency_sids: list[TopologySRLANAdjacencySID] | Unset = UNSET
        if _lan_adjacency_sids is not UNSET:
            lan_adjacency_sids = []
            for lan_adjacency_sids_item_data in _lan_adjacency_sids:
                lan_adjacency_sids_item = TopologySRLANAdjacencySID.from_dict(lan_adjacency_sids_item_data)



                lan_adjacency_sids.append(lan_adjacency_sids_item)


        topology_srmpls_info = cls(
            adjacency_sids=adjacency_sids,
            lan_adjacency_sids=lan_adjacency_sids,
        )


        topology_srmpls_info.additional_properties = d
        return topology_srmpls_info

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
