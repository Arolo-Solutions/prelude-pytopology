from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_srmpls_capabilities import TopologySRMPLSCapabilities
  from ..models.topology_srmpls_node_sid import TopologySRMPLSNodeSID





T = TypeVar("T", bound="TopologySRMPLSNodeInfo")



@_attrs_define
class TopologySRMPLSNodeInfo:
    """ 
        Attributes:
            capabilities (TopologySRMPLSCapabilities | Unset):
            node_sids (list[TopologySRMPLSNodeSID] | Unset):
     """

    capabilities: TopologySRMPLSCapabilities | Unset = UNSET
    node_sids: list[TopologySRMPLSNodeSID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_srmpls_capabilities import TopologySRMPLSCapabilities # noqa: PLC0415
        from ..models.topology_srmpls_node_sid import TopologySRMPLSNodeSID # noqa: PLC0415
        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        node_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.node_sids, Unset):
            node_sids = []
            for node_sids_item_data in self.node_sids:
                node_sids_item = node_sids_item_data.to_dict()
                node_sids.append(node_sids_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if node_sids is not UNSET:
            field_dict["node-sids"] = node_sids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_srmpls_capabilities import TopologySRMPLSCapabilities # noqa: PLC0415
        from ..models.topology_srmpls_node_sid import TopologySRMPLSNodeSID # noqa: PLC0415
        d = dict(src_dict)
        _capabilities = d.pop("capabilities", UNSET)
        capabilities: TopologySRMPLSCapabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = TopologySRMPLSCapabilities.from_dict(_capabilities)




        _node_sids = d.pop("node-sids", UNSET)
        node_sids: list[TopologySRMPLSNodeSID] | Unset = UNSET
        if _node_sids is not UNSET:
            node_sids = []
            for node_sids_item_data in _node_sids:
                node_sids_item = TopologySRMPLSNodeSID.from_dict(node_sids_item_data)



                node_sids.append(node_sids_item)


        topology_srmpls_node_info = cls(
            capabilities=capabilities,
            node_sids=node_sids,
        )


        topology_srmpls_node_info.additional_properties = d
        return topology_srmpls_node_info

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
