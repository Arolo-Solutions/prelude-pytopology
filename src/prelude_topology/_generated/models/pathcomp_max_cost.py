from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompMaxCost")



@_attrs_define
class PathcompMaxCost:
    """ 
        Attributes:
            delay (int | Unset):
            hops (int | Unset):
            igp (int | Unset):
            te (int | Unset):
     """

    delay: int | Unset = UNSET
    hops: int | Unset = UNSET
    igp: int | Unset = UNSET
    te: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        delay = self.delay

        hops = self.hops

        igp = self.igp

        te = self.te


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if delay is not UNSET:
            field_dict["delay"] = delay
        if hops is not UNSET:
            field_dict["hops"] = hops
        if igp is not UNSET:
            field_dict["igp"] = igp
        if te is not UNSET:
            field_dict["te"] = te

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delay = d.pop("delay", UNSET)

        hops = d.pop("hops", UNSET)

        igp = d.pop("igp", UNSET)

        te = d.pop("te", UNSET)

        pathcomp_max_cost = cls(
            delay=delay,
            hops=hops,
            igp=igp,
            te=te,
        )


        pathcomp_max_cost.additional_properties = d
        return pathcomp_max_cost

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
