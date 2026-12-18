from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompEncoding")



@_attrs_define
class PathcompEncoding:
    """ 
        Attributes:
            adjacency_segments (int):
            segments (int):
            carriers (int | Unset):
            optimal (bool | Unset): Optimal is true when the list is the encoder's optimal list for the
                path, false when the encoder found a shorter one, absent (nil) when
                the list was not checked against the encoder: a custom SID list part
                the PCE only verified (7.3 v19).
     """

    adjacency_segments: int
    segments: int
    carriers: int | Unset = UNSET
    optimal: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        adjacency_segments = self.adjacency_segments

        segments = self.segments

        carriers = self.carriers

        optimal = self.optimal


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "adjacency-segments": adjacency_segments,
            "segments": segments,
        })
        if carriers is not UNSET:
            field_dict["carriers"] = carriers
        if optimal is not UNSET:
            field_dict["optimal"] = optimal

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        adjacency_segments = d.pop("adjacency-segments")

        segments = d.pop("segments")

        carriers = d.pop("carriers", UNSET)

        optimal = d.pop("optimal", UNSET)

        pathcomp_encoding = cls(
            adjacency_segments=adjacency_segments,
            segments=segments,
            carriers=carriers,
            optimal=optimal,
        )


        pathcomp_encoding.additional_properties = d
        return pathcomp_encoding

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
