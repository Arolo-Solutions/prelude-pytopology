from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_part import PathcompPart
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_warning_details import PathcompWarningDetails





T = TypeVar("T", bound="PathcompWarning")



@_attrs_define
class PathcompWarning:
    """ 
        Attributes:
            code (str):
            message (str):
            details (PathcompWarningDetails | Unset):
            line (int | Unset):
            part (PathcompPart | Unset):
     """

    code: str
    message: str
    details: PathcompWarningDetails | Unset = UNSET
    line: int | Unset = UNSET
    part: PathcompPart | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_warning_details import PathcompWarningDetails # noqa: PLC0415
        code = self.code

        message = self.message

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        line = self.line

        part: str | Unset = UNSET
        if not isinstance(self.part, Unset):
            part = self.part.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "message": message,
        })
        if details is not UNSET:
            field_dict["details"] = details
        if line is not UNSET:
            field_dict["line"] = line
        if part is not UNSET:
            field_dict["part"] = part

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_warning_details import PathcompWarningDetails # noqa: PLC0415
        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message")

        _details = d.pop("details", UNSET)
        details: PathcompWarningDetails | Unset
        if isinstance(_details,  Unset):
            details = UNSET
        else:
            details = PathcompWarningDetails.from_dict(_details)




        line = d.pop("line", UNSET)

        _part = d.pop("part", UNSET)
        part: PathcompPart | Unset
        if isinstance(_part,  Unset):
            part = UNSET
        else:
            part = PathcompPart(_part)




        pathcomp_warning = cls(
            code=code,
            message=message,
            details=details,
            line=line,
            part=part,
        )


        pathcomp_warning.additional_properties = d
        return pathcomp_warning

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
