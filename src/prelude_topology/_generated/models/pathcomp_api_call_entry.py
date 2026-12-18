from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_call_error import PathcompApiCallError
  from ..models.pathcomp_api_call_request import PathcompApiCallRequest
  from ..models.pathcomp_api_call_result import PathcompApiCallResult
  from ..models.pathcomp_api_call_time import PathcompApiCallTime





T = TypeVar("T", bound="PathcompApiCallEntry")



@_attrs_define
class PathcompApiCallEntry:
    """ 
        Attributes:
            at (str):
            caller (str):
            request (PathcompApiCallRequest):
            status (str): Status is ok or failed; Result is set on ok, Error on failed.
            time (PathcompApiCallTime):
            warnings (list[str]):
            error (PathcompApiCallError | Unset):
            result (PathcompApiCallResult | Unset):
     """

    at: str
    caller: str
    request: PathcompApiCallRequest
    status: str
    time: PathcompApiCallTime
    warnings: list[str]
    error: PathcompApiCallError | Unset = UNSET
    result: PathcompApiCallResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_call_error import PathcompApiCallError # noqa: PLC0415
        from ..models.pathcomp_api_call_request import PathcompApiCallRequest # noqa: PLC0415
        from ..models.pathcomp_api_call_result import PathcompApiCallResult # noqa: PLC0415
        from ..models.pathcomp_api_call_time import PathcompApiCallTime # noqa: PLC0415
        at = self.at

        caller = self.caller

        request = self.request.to_dict()

        status = self.status

        time = self.time.to_dict()

        warnings = self.warnings



        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "at": at,
            "caller": caller,
            "request": request,
            "status": status,
            "time": time,
            "warnings": warnings,
        })
        if error is not UNSET:
            field_dict["error"] = error
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_call_error import PathcompApiCallError # noqa: PLC0415
        from ..models.pathcomp_api_call_request import PathcompApiCallRequest # noqa: PLC0415
        from ..models.pathcomp_api_call_result import PathcompApiCallResult # noqa: PLC0415
        from ..models.pathcomp_api_call_time import PathcompApiCallTime # noqa: PLC0415
        d = dict(src_dict)
        at = d.pop("at")

        caller = d.pop("caller")

        request = PathcompApiCallRequest.from_dict(d.pop("request"))




        status = d.pop("status")

        time = PathcompApiCallTime.from_dict(d.pop("time"))




        warnings = cast(list[str], d.pop("warnings"))


        _error = d.pop("error", UNSET)
        error: PathcompApiCallError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = PathcompApiCallError.from_dict(_error)




        _result = d.pop("result", UNSET)
        result: PathcompApiCallResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = PathcompApiCallResult.from_dict(_result)




        pathcomp_api_call_entry = cls(
            at=at,
            caller=caller,
            request=request,
            status=status,
            time=time,
            warnings=warnings,
            error=error,
            result=result,
        )


        pathcomp_api_call_entry.additional_properties = d
        return pathcomp_api_call_entry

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
