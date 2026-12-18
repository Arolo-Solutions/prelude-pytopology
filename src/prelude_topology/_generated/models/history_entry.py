from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.history_entry_request import HistoryEntryRequest





T = TypeVar("T", bound="HistoryEntry")



@_attrs_define
class HistoryEntry:
    """ 
        Attributes:
            at (str):
            code (None | str):
            domain (str):
            request (HistoryEntryRequest):
            status (int):
     """

    at: str
    code: None | str
    domain: str
    request: HistoryEntryRequest
    status: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.history_entry_request import HistoryEntryRequest # noqa: PLC0415
        at = self.at

        code: None | str
        code = self.code

        domain = self.domain

        request = self.request.to_dict()

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "at": at,
            "code": code,
            "domain": domain,
            "request": request,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.history_entry_request import HistoryEntryRequest # noqa: PLC0415
        d = dict(src_dict)
        at = d.pop("at")

        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        domain = d.pop("domain")

        request = HistoryEntryRequest.from_dict(d.pop("request"))




        status = d.pop("status")

        history_entry = cls(
            at=at,
            code=code,
            domain=domain,
            request=request,
            status=status,
        )


        history_entry.additional_properties = d
        return history_entry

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
