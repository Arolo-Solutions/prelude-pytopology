from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_part import PathcompPart
from ..types import UNSET, Unset






T = TypeVar("T", bound="CustomCodeError")



@_attrs_define
class CustomCodeError:
    """ 
        Attributes:
            message (str):
            part (PathcompPart):
            column (int | Unset):
            line (int | Unset):
     """

    message: str
    part: PathcompPart
    column: int | Unset = UNSET
    line: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message = self.message

        part = self.part.value

        column = self.column

        line = self.line


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "message": message,
            "part": part,
        })
        if column is not UNSET:
            field_dict["column"] = column
        if line is not UNSET:
            field_dict["line"] = line

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        part = PathcompPart(d.pop("part"))




        column = d.pop("column", UNSET)

        line = d.pop("line", UNSET)

        custom_code_error = cls(
            message=message,
            part=part,
            column=column,
            line=line,
        )


        custom_code_error.additional_properties = d
        return custom_code_error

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
