from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompInterpretation")



@_attrs_define
class PathcompInterpretation:
    """ 
        Attributes:
            absolute (bool | Unset):
            index (int | Unset):
            local_label (bool | Unset):
            protected (bool | Unset):
            srgb_of (str | Unset):
     """

    absolute: bool | Unset = UNSET
    index: int | Unset = UNSET
    local_label: bool | Unset = UNSET
    protected: bool | Unset = UNSET
    srgb_of: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        absolute = self.absolute

        index = self.index

        local_label = self.local_label

        protected = self.protected

        srgb_of = self.srgb_of


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if absolute is not UNSET:
            field_dict["absolute"] = absolute
        if index is not UNSET:
            field_dict["index"] = index
        if local_label is not UNSET:
            field_dict["local-label"] = local_label
        if protected is not UNSET:
            field_dict["protected"] = protected
        if srgb_of is not UNSET:
            field_dict["srgb-of"] = srgb_of

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        absolute = d.pop("absolute", UNSET)

        index = d.pop("index", UNSET)

        local_label = d.pop("local-label", UNSET)

        protected = d.pop("protected", UNSET)

        srgb_of = d.pop("srgb-of", UNSET)

        pathcomp_interpretation = cls(
            absolute=absolute,
            index=index,
            local_label=local_label,
            protected=protected,
            srgb_of=srgb_of,
        )


        pathcomp_interpretation.additional_properties = d
        return pathcomp_interpretation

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
