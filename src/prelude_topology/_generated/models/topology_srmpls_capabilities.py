from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_label_range import TopologyLabelRange





T = TypeVar("T", bound="TopologySRMPLSCapabilities")



@_attrs_define
class TopologySRMPLSCapabilities:
    """ 
        Attributes:
            ipv4_supported (bool): MPLS data-plane capabilities
            ipv6_supported (bool): V-flag: Node can use MPLS with IPv6
            srgb_base (int): SRGBBase / SRGBRange and SRLBBase / SRLBRange repeat the first range of
                each block (base and size), for the readers of the single-range model.
            srgb_range (int):
            srgb_ranges (list[TopologyLabelRange] | Unset): SR Global Block (SRGB, TLV 1034): every range, in the advertised
                order
                (spec 3.3 P9). Prefix SID indexes map through them in that order
                (LabelRanges.IndexToLabel). Change it through SetSRGB.
            srlb_base (int | Unset):
            srlb_range (int | Unset):
            srlb_ranges (list[TopologyLabelRange] | Unset): SR Local Block (SRLB, TLV 1036): every range, in the advertised
                order.
                Change it through SetSRLB.
     """

    ipv4_supported: bool
    ipv6_supported: bool
    srgb_base: int
    srgb_range: int
    srgb_ranges: list[TopologyLabelRange] | Unset = UNSET
    srlb_base: int | Unset = UNSET
    srlb_range: int | Unset = UNSET
    srlb_ranges: list[TopologyLabelRange] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_label_range import TopologyLabelRange # noqa: PLC0415
        ipv4_supported = self.ipv4_supported

        ipv6_supported = self.ipv6_supported

        srgb_base = self.srgb_base

        srgb_range = self.srgb_range

        srgb_ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.srgb_ranges, Unset):
            srgb_ranges = []
            for srgb_ranges_item_data in self.srgb_ranges:
                srgb_ranges_item = srgb_ranges_item_data.to_dict()
                srgb_ranges.append(srgb_ranges_item)



        srlb_base = self.srlb_base

        srlb_range = self.srlb_range

        srlb_ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.srlb_ranges, Unset):
            srlb_ranges = []
            for srlb_ranges_item_data in self.srlb_ranges:
                srlb_ranges_item = srlb_ranges_item_data.to_dict()
                srlb_ranges.append(srlb_ranges_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ipv4-supported": ipv4_supported,
            "ipv6-supported": ipv6_supported,
            "srgb-base": srgb_base,
            "srgb-range": srgb_range,
        })
        if srgb_ranges is not UNSET:
            field_dict["srgb-ranges"] = srgb_ranges
        if srlb_base is not UNSET:
            field_dict["srlb-base"] = srlb_base
        if srlb_range is not UNSET:
            field_dict["srlb-range"] = srlb_range
        if srlb_ranges is not UNSET:
            field_dict["srlb-ranges"] = srlb_ranges

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_label_range import TopologyLabelRange # noqa: PLC0415
        d = dict(src_dict)
        ipv4_supported = d.pop("ipv4-supported")

        ipv6_supported = d.pop("ipv6-supported")

        srgb_base = d.pop("srgb-base")

        srgb_range = d.pop("srgb-range")

        _srgb_ranges = d.pop("srgb-ranges", UNSET)
        srgb_ranges: list[TopologyLabelRange] | Unset = UNSET
        if _srgb_ranges is not UNSET:
            srgb_ranges = []
            for srgb_ranges_item_data in _srgb_ranges:
                srgb_ranges_item = TopologyLabelRange.from_dict(srgb_ranges_item_data)



                srgb_ranges.append(srgb_ranges_item)


        srlb_base = d.pop("srlb-base", UNSET)

        srlb_range = d.pop("srlb-range", UNSET)

        _srlb_ranges = d.pop("srlb-ranges", UNSET)
        srlb_ranges: list[TopologyLabelRange] | Unset = UNSET
        if _srlb_ranges is not UNSET:
            srlb_ranges = []
            for srlb_ranges_item_data in _srlb_ranges:
                srlb_ranges_item = TopologyLabelRange.from_dict(srlb_ranges_item_data)



                srlb_ranges.append(srlb_ranges_item)


        topology_srmpls_capabilities = cls(
            ipv4_supported=ipv4_supported,
            ipv6_supported=ipv6_supported,
            srgb_base=srgb_base,
            srgb_range=srgb_range,
            srgb_ranges=srgb_ranges,
            srlb_base=srlb_base,
            srlb_range=srlb_range,
            srlb_ranges=srlb_ranges,
        )


        topology_srmpls_capabilities.additional_properties = d
        return topology_srmpls_capabilities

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
