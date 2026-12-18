from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_part_stats import PathcompApiPartStats
  from ..models.pathcomp_api_time_stats import PathcompApiTimeStats





T = TypeVar("T", bound="PathcompApiRunTime")



@_attrs_define
class PathcompApiRunTime:
    """ 
        Attributes:
            atomic_path (None | PathcompApiPartStats):
            calls (int):
            global_ (None | PathcompApiTimeStats):
            sid_list (None | PathcompApiPartStats):
            since (str):
            version (int):
     """

    atomic_path: None | PathcompApiPartStats
    calls: int
    global_: None | PathcompApiTimeStats
    sid_list: None | PathcompApiPartStats
    since: str
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_part_stats import PathcompApiPartStats # noqa: PLC0415
        from ..models.pathcomp_api_time_stats import PathcompApiTimeStats # noqa: PLC0415
        atomic_path: dict[str, Any] | None
        if isinstance(self.atomic_path, PathcompApiPartStats):
            atomic_path = self.atomic_path.to_dict()
        else:
            atomic_path = self.atomic_path

        calls = self.calls

        global_: dict[str, Any] | None
        if isinstance(self.global_, PathcompApiTimeStats):
            global_ = self.global_.to_dict()
        else:
            global_ = self.global_

        sid_list: dict[str, Any] | None
        if isinstance(self.sid_list, PathcompApiPartStats):
            sid_list = self.sid_list.to_dict()
        else:
            sid_list = self.sid_list

        since = self.since

        version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "atomic-path": atomic_path,
            "calls": calls,
            "global": global_,
            "sid-list": sid_list,
            "since": since,
            "version": version,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_part_stats import PathcompApiPartStats # noqa: PLC0415
        from ..models.pathcomp_api_time_stats import PathcompApiTimeStats # noqa: PLC0415
        d = dict(src_dict)
        def _parse_atomic_path(data: object) -> None | PathcompApiPartStats:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                atomic_path_type_1 = PathcompApiPartStats.from_dict(data)



                return atomic_path_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PathcompApiPartStats, data)

        atomic_path = _parse_atomic_path(d.pop("atomic-path"))


        calls = d.pop("calls")

        def _parse_global_(data: object) -> None | PathcompApiTimeStats:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                global_type_1 = PathcompApiTimeStats.from_dict(data)



                return global_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PathcompApiTimeStats, data)

        global_ = _parse_global_(d.pop("global"))


        def _parse_sid_list(data: object) -> None | PathcompApiPartStats:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sid_list_type_1 = PathcompApiPartStats.from_dict(data)



                return sid_list_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PathcompApiPartStats, data)

        sid_list = _parse_sid_list(d.pop("sid-list"))


        since = d.pop("since")

        version = d.pop("version")

        pathcomp_api_run_time = cls(
            atomic_path=atomic_path,
            calls=calls,
            global_=global_,
            sid_list=sid_list,
            since=since,
            version=version,
        )


        pathcomp_api_run_time.additional_properties = d
        return pathcomp_api_run_time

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
