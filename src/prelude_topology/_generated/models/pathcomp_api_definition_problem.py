from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_code import PathcompCode
from typing import cast

if TYPE_CHECKING:
  from ..models.custom_field_error import CustomFieldError
  from ..models.pathcomp_api_definition_details import PathcompApiDefinitionDetails





T = TypeVar("T", bound="PathcompApiDefinitionProblem")



@_attrs_define
class PathcompApiDefinitionProblem:
    """ 
        Attributes:
            code (PathcompCode):
            detail (str):
            details (PathcompApiDefinitionDetails):
            errors (list[CustomFieldError]):
            instance (str):
            status (int):
            title (str):
            type_ (str):
     """

    code: PathcompCode
    detail: str
    details: PathcompApiDefinitionDetails
    errors: list[CustomFieldError]
    instance: str
    status: int
    title: str
    type_: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_field_error import CustomFieldError # noqa: PLC0415
        from ..models.pathcomp_api_definition_details import PathcompApiDefinitionDetails # noqa: PLC0415
        code = self.code.value

        detail = self.detail

        details = self.details.to_dict()

        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)



        instance = self.instance

        status = self.status

        title = self.title

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "detail": detail,
            "details": details,
            "errors": errors,
            "instance": instance,
            "status": status,
            "title": title,
            "type": type_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_field_error import CustomFieldError # noqa: PLC0415
        from ..models.pathcomp_api_definition_details import PathcompApiDefinitionDetails # noqa: PLC0415
        d = dict(src_dict)
        code = PathcompCode(d.pop("code"))




        detail = d.pop("detail")

        details = PathcompApiDefinitionDetails.from_dict(d.pop("details"))




        errors = []
        _errors = d.pop("errors")
        for errors_item_data in (_errors):
            errors_item = CustomFieldError.from_dict(errors_item_data)



            errors.append(errors_item)


        instance = d.pop("instance")

        status = d.pop("status")

        title = d.pop("title")

        type_ = d.pop("type")

        pathcomp_api_definition_problem = cls(
            code=code,
            detail=detail,
            details=details,
            errors=errors,
            instance=instance,
            status=status,
            title=title,
            type_=type_,
        )


        pathcomp_api_definition_problem.additional_properties = d
        return pathcomp_api_definition_problem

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
