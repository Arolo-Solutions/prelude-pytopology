from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.custom_code_error import CustomCodeError





T = TypeVar("T", bound="PathcompApiDefinitionDetails")



@_attrs_define
class PathcompApiDefinitionDetails:
    """ 
        Attributes:
            code_errors (list[CustomCodeError] | Unset): CodeErrors are the errors of the code parts found by the compiler:
                part, line, column (1-based, absent without a position) and message.
     """

    code_errors: list[CustomCodeError] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_code_error import CustomCodeError # noqa: PLC0415
        code_errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.code_errors, Unset):
            code_errors = []
            for code_errors_item_data in self.code_errors:
                code_errors_item = code_errors_item_data.to_dict()
                code_errors.append(code_errors_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code_errors is not UNSET:
            field_dict["code-errors"] = code_errors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_code_error import CustomCodeError # noqa: PLC0415
        d = dict(src_dict)
        _code_errors = d.pop("code-errors", UNSET)
        code_errors: list[CustomCodeError] | Unset = UNSET
        if _code_errors is not UNSET:
            code_errors = []
            for code_errors_item_data in _code_errors:
                code_errors_item = CustomCodeError.from_dict(code_errors_item_data)



                code_errors.append(code_errors_item)


        pathcomp_api_definition_details = cls(
            code_errors=code_errors,
        )


        pathcomp_api_definition_details.additional_properties = d
        return pathcomp_api_definition_details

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
