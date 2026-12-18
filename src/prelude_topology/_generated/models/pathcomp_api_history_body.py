from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_history_body_request import PathcompApiHistoryBodyRequest





T = TypeVar("T", bound="PathcompApiHistoryBody")



@_attrs_define
class PathcompApiHistoryBody:
    """ 
        Attributes:
            request (PathcompApiHistoryBodyRequest):
            status (int):
            code (None | str | Unset):
     """

    request: PathcompApiHistoryBodyRequest
    status: int
    code: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_history_body_request import PathcompApiHistoryBodyRequest # noqa: PLC0415
        request = self.request.to_dict()

        status = self.status

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "request": request,
            "status": status,
        })
        if code is not UNSET:
            field_dict["code"] = code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_history_body_request import PathcompApiHistoryBodyRequest # noqa: PLC0415
        d = dict(src_dict)
        request = PathcompApiHistoryBodyRequest.from_dict(d.pop("request"))




        status = d.pop("status")

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        pathcomp_api_history_body = cls(
            request=request,
            status=status,
            code=code,
        )


        pathcomp_api_history_body.additional_properties = d
        return pathcomp_api_history_body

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
