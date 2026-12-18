from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PathcompCost")



@_attrs_define
class PathcompCost:
    """ 
        Attributes:
            delay (int | None):
            hops (int):
            igp (int | None):
            te (int | None):
     """

    delay: int | None
    hops: int
    igp: int | None
    te: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        delay: int | None
        delay = self.delay

        hops = self.hops

        igp: int | None
        igp = self.igp

        te: int | None
        te = self.te


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "delay": delay,
            "hops": hops,
            "igp": igp,
            "te": te,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_delay(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        delay = _parse_delay(d.pop("delay"))


        hops = d.pop("hops")

        def _parse_igp(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        igp = _parse_igp(d.pop("igp"))


        def _parse_te(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        te = _parse_te(d.pop("te"))


        pathcomp_cost = cls(
            delay=delay,
            hops=hops,
            igp=igp,
            te=te,
        )


        pathcomp_cost.additional_properties = d
        return pathcomp_cost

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
