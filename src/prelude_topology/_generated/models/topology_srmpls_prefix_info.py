from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_srmpls_prefix_sid import TopologySRMPLSPrefixSID





T = TypeVar("T", bound="TopologySRMPLSPrefixInfo")



@_attrs_define
class TopologySRMPLSPrefixInfo:
    """ 
        Attributes:
            prefix_sids (list[TopologySRMPLSPrefixSID] | Unset):
     """

    prefix_sids: list[TopologySRMPLSPrefixSID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_srmpls_prefix_sid import TopologySRMPLSPrefixSID # noqa: PLC0415
        prefix_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.prefix_sids, Unset):
            prefix_sids = []
            for prefix_sids_item_data in self.prefix_sids:
                prefix_sids_item = prefix_sids_item_data.to_dict()
                prefix_sids.append(prefix_sids_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if prefix_sids is not UNSET:
            field_dict["prefix-sids"] = prefix_sids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_srmpls_prefix_sid import TopologySRMPLSPrefixSID # noqa: PLC0415
        d = dict(src_dict)
        _prefix_sids = d.pop("prefix-sids", UNSET)
        prefix_sids: list[TopologySRMPLSPrefixSID] | Unset = UNSET
        if _prefix_sids is not UNSET:
            prefix_sids = []
            for prefix_sids_item_data in _prefix_sids:
                prefix_sids_item = TopologySRMPLSPrefixSID.from_dict(prefix_sids_item_data)



                prefix_sids.append(prefix_sids_item)


        topology_srmpls_prefix_info = cls(
            prefix_sids=prefix_sids,
        )


        topology_srmpls_prefix_info.additional_properties = d
        return topology_srmpls_prefix_info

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
