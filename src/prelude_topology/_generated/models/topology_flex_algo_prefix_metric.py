from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyFlexAlgoPrefixMetric")



@_attrs_define
class TopologyFlexAlgoPrefixMetric:
    """ 
        Attributes:
            algorithm (int):
            external (bool): External is the E-flag (0x80: external metric), OSPF only: the flags
                MUST be 0 in IS-IS (RFC 9351 4), where it is always false.
            flags (int): raw flags octet
            metric (int):
     """

    algorithm: int
    external: bool
    flags: int
    metric: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        external = self.external

        flags = self.flags

        metric = self.metric


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "external": external,
            "flags": flags,
            "metric": metric,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        external = d.pop("external")

        flags = d.pop("flags")

        metric = d.pop("metric")

        topology_flex_algo_prefix_metric = cls(
            algorithm=algorithm,
            external=external,
            flags=flags,
            metric=metric,
        )


        topology_flex_algo_prefix_metric.additional_properties = d
        return topology_flex_algo_prefix_metric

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
