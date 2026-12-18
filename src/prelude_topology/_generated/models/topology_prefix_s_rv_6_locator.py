from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TopologyPrefixSRv6Locator")



@_attrs_define
class TopologyPrefixSRv6Locator:
    """ 
        Attributes:
            algorithm (int):
            flags (int): Flags is the raw flags octet; Down repeats the IS-IS D-flag (0x80,
                RFC 9352: leaked from L2 to L1), nil for another IGP (question G3-2).
            metric (int):
            d_flag (bool | Unset):
     """

    algorithm: int
    flags: int
    metric: int
    d_flag: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        flags = self.flags

        metric = self.metric

        d_flag = self.d_flag


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "flags": flags,
            "metric": metric,
        })
        if d_flag is not UNSET:
            field_dict["d-flag"] = d_flag

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        flags = d.pop("flags")

        metric = d.pop("metric")

        d_flag = d.pop("d-flag", UNSET)

        topology_prefix_s_rv_6_locator = cls(
            algorithm=algorithm,
            flags=flags,
            metric=metric,
            d_flag=d_flag,
        )


        topology_prefix_s_rv_6_locator.additional_properties = d
        return topology_prefix_s_rv_6_locator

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
