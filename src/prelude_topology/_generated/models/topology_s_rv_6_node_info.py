from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_s_rv_6_capabilities import TopologySRv6Capabilities
  from ..models.topology_s_rv_6_locator import TopologySRv6Locator
  from ..models.topology_s_rv_6sid import TopologySRv6SID





T = TypeVar("T", bound="TopologySRv6NodeInfo")



@_attrs_define
class TopologySRv6NodeInfo:
    """ 
        Attributes:
            capabilities (TopologySRv6Capabilities | Unset):
            locators (list[TopologySRv6Locator] | Unset): Locators is the locator view, for display: one entry per locator
                prefix of the node, whatever the number of SIDs under it.
            sids (list[TopologySRv6SID] | Unset): SIDs lists every SRv6 SID of the node (SRv6 SID NLRI, spec 3.4 P13),
                sorted by SID value, then scope, then MT-ID. It is aggregated from the
                SID store of the graph (srv6.go).
     """

    capabilities: TopologySRv6Capabilities | Unset = UNSET
    locators: list[TopologySRv6Locator] | Unset = UNSET
    sids: list[TopologySRv6SID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_s_rv_6_capabilities import TopologySRv6Capabilities # noqa: PLC0415
        from ..models.topology_s_rv_6_locator import TopologySRv6Locator # noqa: PLC0415
        from ..models.topology_s_rv_6sid import TopologySRv6SID # noqa: PLC0415
        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        locators: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.locators, Unset):
            locators = []
            for locators_item_data in self.locators:
                locators_item = locators_item_data.to_dict()
                locators.append(locators_item)



        sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sids, Unset):
            sids = []
            for sids_item_data in self.sids:
                sids_item = sids_item_data.to_dict()
                sids.append(sids_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if locators is not UNSET:
            field_dict["locators"] = locators
        if sids is not UNSET:
            field_dict["sids"] = sids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_s_rv_6_capabilities import TopologySRv6Capabilities # noqa: PLC0415
        from ..models.topology_s_rv_6_locator import TopologySRv6Locator # noqa: PLC0415
        from ..models.topology_s_rv_6sid import TopologySRv6SID # noqa: PLC0415
        d = dict(src_dict)
        _capabilities = d.pop("capabilities", UNSET)
        capabilities: TopologySRv6Capabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = TopologySRv6Capabilities.from_dict(_capabilities)




        _locators = d.pop("locators", UNSET)
        locators: list[TopologySRv6Locator] | Unset = UNSET
        if _locators is not UNSET:
            locators = []
            for locators_item_data in _locators:
                locators_item = TopologySRv6Locator.from_dict(locators_item_data)



                locators.append(locators_item)


        _sids = d.pop("sids", UNSET)
        sids: list[TopologySRv6SID] | Unset = UNSET
        if _sids is not UNSET:
            sids = []
            for sids_item_data in _sids:
                sids_item = TopologySRv6SID.from_dict(sids_item_data)



                sids.append(sids_item)


        topology_s_rv_6_node_info = cls(
            capabilities=capabilities,
            locators=locators,
            sids=sids,
        )


        topology_s_rv_6_node_info.additional_properties = d
        return topology_s_rv_6_node_info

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
