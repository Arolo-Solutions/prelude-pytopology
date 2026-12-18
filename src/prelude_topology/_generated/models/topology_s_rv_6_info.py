from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_s_rv_6_end_xsid import TopologySRv6EndXSID
  from ..models.topology_s_rv_6lan_end_xsid import TopologySRv6LANEndXSID





T = TypeVar("T", bound="TopologySRv6Info")



@_attrs_define
class TopologySRv6Info:
    """ 
        Attributes:
            end_x_sids (list[TopologySRv6EndXSID] | Unset):
            lan_end_x_sids (list[TopologySRv6LANEndXSID] | Unset): LANEndXSIDs are the LAN End.X SIDs per LAN neighbor (TLV
                1107/1108, P15).
     """

    end_x_sids: list[TopologySRv6EndXSID] | Unset = UNSET
    lan_end_x_sids: list[TopologySRv6LANEndXSID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_s_rv_6_end_xsid import TopologySRv6EndXSID # noqa: PLC0415
        from ..models.topology_s_rv_6lan_end_xsid import TopologySRv6LANEndXSID # noqa: PLC0415
        end_x_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.end_x_sids, Unset):
            end_x_sids = []
            for end_x_sids_item_data in self.end_x_sids:
                end_x_sids_item = end_x_sids_item_data.to_dict()
                end_x_sids.append(end_x_sids_item)



        lan_end_x_sids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lan_end_x_sids, Unset):
            lan_end_x_sids = []
            for lan_end_x_sids_item_data in self.lan_end_x_sids:
                lan_end_x_sids_item = lan_end_x_sids_item_data.to_dict()
                lan_end_x_sids.append(lan_end_x_sids_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if end_x_sids is not UNSET:
            field_dict["end-x-sids"] = end_x_sids
        if lan_end_x_sids is not UNSET:
            field_dict["lan-end-x-sids"] = lan_end_x_sids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_s_rv_6_end_xsid import TopologySRv6EndXSID # noqa: PLC0415
        from ..models.topology_s_rv_6lan_end_xsid import TopologySRv6LANEndXSID # noqa: PLC0415
        d = dict(src_dict)
        _end_x_sids = d.pop("end-x-sids", UNSET)
        end_x_sids: list[TopologySRv6EndXSID] | Unset = UNSET
        if _end_x_sids is not UNSET:
            end_x_sids = []
            for end_x_sids_item_data in _end_x_sids:
                end_x_sids_item = TopologySRv6EndXSID.from_dict(end_x_sids_item_data)



                end_x_sids.append(end_x_sids_item)


        _lan_end_x_sids = d.pop("lan-end-x-sids", UNSET)
        lan_end_x_sids: list[TopologySRv6LANEndXSID] | Unset = UNSET
        if _lan_end_x_sids is not UNSET:
            lan_end_x_sids = []
            for lan_end_x_sids_item_data in _lan_end_x_sids:
                lan_end_x_sids_item = TopologySRv6LANEndXSID.from_dict(lan_end_x_sids_item_data)



                lan_end_x_sids.append(lan_end_x_sids_item)


        topology_s_rv_6_info = cls(
            end_x_sids=end_x_sids,
            lan_end_x_sids=lan_end_x_sids,
        )


        topology_s_rv_6_info.additional_properties = d
        return topology_s_rv_6_info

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
