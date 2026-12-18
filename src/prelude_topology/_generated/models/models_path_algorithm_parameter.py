from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ModelsPathAlgorithmParameter")



@_attrs_define
class ModelsPathAlgorithmParameter:
    """ 
        Attributes:
            name (str):
            type_ (str):
            default (list[int] | Unset):
            description (str | Unset):
            max_ (list[int] | Unset):
            max_items (int | Unset):
            max_length (int | Unset):
            min_ (list[int] | Unset):
            pattern (str | Unset):
            required (bool | Unset): absent in a request: false
            values (list[str] | Unset):
     """

    name: str
    type_: str
    default: list[int] | Unset = UNSET
    description: str | Unset = UNSET
    max_: list[int] | Unset = UNSET
    max_items: int | Unset = UNSET
    max_length: int | Unset = UNSET
    min_: list[int] | Unset = UNSET
    pattern: str | Unset = UNSET
    required: bool | Unset = UNSET
    values: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        default: list[int] | Unset = UNSET
        if not isinstance(self.default, Unset):
            default = self.default



        description = self.description

        max_: list[int] | Unset = UNSET
        if not isinstance(self.max_, Unset):
            max_ = self.max_



        max_items = self.max_items

        max_length = self.max_length

        min_: list[int] | Unset = UNSET
        if not isinstance(self.min_, Unset):
            min_ = self.min_



        pattern = self.pattern

        required = self.required

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "type": type_,
        })
        if default is not UNSET:
            field_dict["default"] = default
        if description is not UNSET:
            field_dict["description"] = description
        if max_ is not UNSET:
            field_dict["max"] = max_
        if max_items is not UNSET:
            field_dict["max-items"] = max_items
        if max_length is not UNSET:
            field_dict["max-length"] = max_length
        if min_ is not UNSET:
            field_dict["min"] = min_
        if pattern is not UNSET:
            field_dict["pattern"] = pattern
        if required is not UNSET:
            field_dict["required"] = required
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        default = cast(list[int], d.pop("default", UNSET))


        description = d.pop("description", UNSET)

        max_ = cast(list[int], d.pop("max", UNSET))


        max_items = d.pop("max-items", UNSET)

        max_length = d.pop("max-length", UNSET)

        min_ = cast(list[int], d.pop("min", UNSET))


        pattern = d.pop("pattern", UNSET)

        required = d.pop("required", UNSET)

        values = cast(list[str], d.pop("values", UNSET))


        models_path_algorithm_parameter = cls(
            name=name,
            type_=type_,
            default=default,
            description=description,
            max_=max_,
            max_items=max_items,
            max_length=max_length,
            min_=min_,
            pattern=pattern,
            required=required,
            values=values,
        )


        models_path_algorithm_parameter.additional_properties = d
        return models_path_algorithm_parameter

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
