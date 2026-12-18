from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PathcompApiTimeStats")



@_attrs_define
class PathcompApiTimeStats:
    """ 
        Attributes:
            avg_ms (float):
            max_ms (float):
            min_ms (float):
     """

    avg_ms: float
    max_ms: float
    min_ms: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        avg_ms = self.avg_ms

        max_ms = self.max_ms

        min_ms = self.min_ms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "avg-ms": avg_ms,
            "max-ms": max_ms,
            "min-ms": min_ms,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        avg_ms = d.pop("avg-ms")

        max_ms = d.pop("max-ms")

        min_ms = d.pop("min-ms")

        pathcomp_api_time_stats = cls(
            avg_ms=avg_ms,
            max_ms=max_ms,
            min_ms=min_ms,
        )


        pathcomp_api_time_stats.additional_properties = d
        return pathcomp_api_time_stats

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
