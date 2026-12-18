from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_part_time import PathcompApiPartTime





T = TypeVar("T", bound="PathcompApiCallTime")



@_attrs_define
class PathcompApiCallTime:
    """ 
        Attributes:
            atomic_path (None | PathcompApiPartTime):
            global_ms (float):
            sid_list (None | PathcompApiPartTime):
     """

    atomic_path: None | PathcompApiPartTime
    global_ms: float
    sid_list: None | PathcompApiPartTime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_part_time import PathcompApiPartTime # noqa: PLC0415
        atomic_path: dict[str, Any] | None
        if isinstance(self.atomic_path, PathcompApiPartTime):
            atomic_path = self.atomic_path.to_dict()
        else:
            atomic_path = self.atomic_path

        global_ms = self.global_ms

        sid_list: dict[str, Any] | None
        if isinstance(self.sid_list, PathcompApiPartTime):
            sid_list = self.sid_list.to_dict()
        else:
            sid_list = self.sid_list


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "atomic-path": atomic_path,
            "global-ms": global_ms,
            "sid-list": sid_list,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_part_time import PathcompApiPartTime # noqa: PLC0415
        d = dict(src_dict)
        def _parse_atomic_path(data: object) -> None | PathcompApiPartTime:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                atomic_path_type_1 = PathcompApiPartTime.from_dict(data)



                return atomic_path_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PathcompApiPartTime, data)

        atomic_path = _parse_atomic_path(d.pop("atomic-path"))


        global_ms = d.pop("global-ms")

        def _parse_sid_list(data: object) -> None | PathcompApiPartTime:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sid_list_type_1 = PathcompApiPartTime.from_dict(data)



                return sid_list_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PathcompApiPartTime, data)

        sid_list = _parse_sid_list(d.pop("sid-list"))


        pathcomp_api_call_time = cls(
            atomic_path=atomic_path,
            global_ms=global_ms,
            sid_list=sid_list,
        )


        pathcomp_api_call_time.additional_properties = d
        return pathcomp_api_call_time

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
