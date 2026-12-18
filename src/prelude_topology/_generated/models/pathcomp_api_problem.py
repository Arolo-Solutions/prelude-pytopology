from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_code import PathcompCode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_problem_details import PathcompApiProblemDetails
  from ..models.pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun
  from ..models.pathcomp_log_entry import PathcompLogEntry
  from ..models.pathcomp_warning import PathcompWarning
  from ..models.request_problem_error import RequestProblemError





T = TypeVar("T", bound="PathcompApiProblem")



@_attrs_define
class PathcompApiProblem:
    """ 
        Attributes:
            code (PathcompCode):
            detail (str):
            details (PathcompApiProblemDetails):
            instance (str):
            status (int):
            title (str):
            type_ (str):
            custom_algorithm (PathcompCustomAlgorithmRun | Unset):
            errors (list[RequestProblemError] | Unset):
            logs (list[PathcompLogEntry] | Unset):
            warnings (list[PathcompWarning] | Unset):
     """

    code: PathcompCode
    detail: str
    details: PathcompApiProblemDetails
    instance: str
    status: int
    title: str
    type_: str
    custom_algorithm: PathcompCustomAlgorithmRun | Unset = UNSET
    errors: list[RequestProblemError] | Unset = UNSET
    logs: list[PathcompLogEntry] | Unset = UNSET
    warnings: list[PathcompWarning] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_problem_details import PathcompApiProblemDetails # noqa: PLC0415
        from ..models.pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun # noqa: PLC0415
        from ..models.pathcomp_log_entry import PathcompLogEntry # noqa: PLC0415
        from ..models.pathcomp_warning import PathcompWarning # noqa: PLC0415
        from ..models.request_problem_error import RequestProblemError # noqa: PLC0415
        code = self.code.value

        detail = self.detail

        details = self.details.to_dict()

        instance = self.instance

        status = self.status

        title = self.title

        type_ = self.type_

        custom_algorithm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_algorithm, Unset):
            custom_algorithm = self.custom_algorithm.to_dict()

        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)



        logs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.logs, Unset):
            logs = []
            for logs_item_data in self.logs:
                logs_item = logs_item_data.to_dict()
                logs.append(logs_item)



        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "detail": detail,
            "details": details,
            "instance": instance,
            "status": status,
            "title": title,
            "type": type_,
        })
        if custom_algorithm is not UNSET:
            field_dict["custom-algorithm"] = custom_algorithm
        if errors is not UNSET:
            field_dict["errors"] = errors
        if logs is not UNSET:
            field_dict["logs"] = logs
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_problem_details import PathcompApiProblemDetails # noqa: PLC0415
        from ..models.pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun # noqa: PLC0415
        from ..models.pathcomp_log_entry import PathcompLogEntry # noqa: PLC0415
        from ..models.pathcomp_warning import PathcompWarning # noqa: PLC0415
        from ..models.request_problem_error import RequestProblemError # noqa: PLC0415
        d = dict(src_dict)
        code = PathcompCode(d.pop("code"))




        detail = d.pop("detail")

        details = PathcompApiProblemDetails.from_dict(d.pop("details"))




        instance = d.pop("instance")

        status = d.pop("status")

        title = d.pop("title")

        type_ = d.pop("type")

        _custom_algorithm = d.pop("custom-algorithm", UNSET)
        custom_algorithm: PathcompCustomAlgorithmRun | Unset
        if isinstance(_custom_algorithm,  Unset):
            custom_algorithm = UNSET
        else:
            custom_algorithm = PathcompCustomAlgorithmRun.from_dict(_custom_algorithm)




        _errors = d.pop("errors", UNSET)
        errors: list[RequestProblemError] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = RequestProblemError.from_dict(errors_item_data)



                errors.append(errors_item)


        _logs = d.pop("logs", UNSET)
        logs: list[PathcompLogEntry] | Unset = UNSET
        if _logs is not UNSET:
            logs = []
            for logs_item_data in _logs:
                logs_item = PathcompLogEntry.from_dict(logs_item_data)



                logs.append(logs_item)


        _warnings = d.pop("warnings", UNSET)
        warnings: list[PathcompWarning] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = PathcompWarning.from_dict(warnings_item_data)



                warnings.append(warnings_item)


        pathcomp_api_problem = cls(
            code=code,
            detail=detail,
            details=details,
            instance=instance,
            status=status,
            title=title,
            type_=type_,
            custom_algorithm=custom_algorithm,
            errors=errors,
            logs=logs,
            warnings=warnings,
        )


        pathcomp_api_problem.additional_properties = d
        return pathcomp_api_problem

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
