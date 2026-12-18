from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyLinkDelay")



@_attrs_define
class TopologyLinkDelay:
    """ 
        Attributes:
            average (int): Average/current delay in microseconds
            jitter (int): Delay variance in microseconds
            max_ (int): Maximum delay in microseconds
            min_ (int): Minimum delay in microseconds
     """

    average: int
    jitter: int
    max_: int
    min_: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        average = self.average

        jitter = self.jitter

        max_ = self.max_

        min_ = self.min_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "average": average,
            "jitter": jitter,
            "max": max_,
            "min": min_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        average = d.pop("average")

        jitter = d.pop("jitter")

        max_ = d.pop("max")

        min_ = d.pop("min")

        topology_link_delay = cls(
            average=average,
            jitter=jitter,
            max_=max_,
            min_=min_,
        )


        topology_link_delay.additional_properties = d
        return topology_link_delay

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
