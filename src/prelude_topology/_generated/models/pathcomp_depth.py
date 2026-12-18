from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompDepth")



@_attrs_define
class PathcompDepth:
    """ 
        Attributes:
            carriers (int | Unset):
            labels (int | Unset):
            msd (int | Unset):
     """

    carriers: int | Unset = UNSET
    labels: int | Unset = UNSET
    msd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        carriers = self.carriers

        labels = self.labels

        msd = self.msd


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if carriers is not UNSET:
            field_dict["carriers"] = carriers
        if labels is not UNSET:
            field_dict["labels"] = labels
        if msd is not UNSET:
            field_dict["msd"] = msd

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        carriers = d.pop("carriers", UNSET)

        labels = d.pop("labels", UNSET)

        msd = d.pop("msd", UNSET)

        pathcomp_depth = cls(
            carriers=carriers,
            labels=labels,
            msd=msd,
        )


        pathcomp_depth.additional_properties = d
        return pathcomp_depth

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
