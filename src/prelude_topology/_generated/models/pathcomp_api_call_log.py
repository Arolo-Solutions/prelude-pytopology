from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_call_entry import PathcompApiCallEntry
  from ..models.pathcomp_api_run_time import PathcompApiRunTime





T = TypeVar("T", bound="PathcompApiCallLog")



@_attrs_define
class PathcompApiCallLog:
    """ 
        Attributes:
            calls (list[PathcompApiCallEntry]):
            monitor (bool):
            name (str):
            version (int):
            run_time (PathcompApiRunTime | Unset):
     """

    calls: list[PathcompApiCallEntry]
    monitor: bool
    name: str
    version: int
    run_time: PathcompApiRunTime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_call_entry import PathcompApiCallEntry # noqa: PLC0415
        from ..models.pathcomp_api_run_time import PathcompApiRunTime # noqa: PLC0415
        calls = []
        for calls_item_data in self.calls:
            calls_item = calls_item_data.to_dict()
            calls.append(calls_item)



        monitor = self.monitor

        name = self.name

        version = self.version

        run_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_time, Unset):
            run_time = self.run_time.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "calls": calls,
            "monitor": monitor,
            "name": name,
            "version": version,
        })
        if run_time is not UNSET:
            field_dict["run-time"] = run_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_call_entry import PathcompApiCallEntry # noqa: PLC0415
        from ..models.pathcomp_api_run_time import PathcompApiRunTime # noqa: PLC0415
        d = dict(src_dict)
        calls = []
        _calls = d.pop("calls")
        for calls_item_data in (_calls):
            calls_item = PathcompApiCallEntry.from_dict(calls_item_data)



            calls.append(calls_item)


        monitor = d.pop("monitor")

        name = d.pop("name")

        version = d.pop("version")

        _run_time = d.pop("run-time", UNSET)
        run_time: PathcompApiRunTime | Unset
        if isinstance(_run_time,  Unset):
            run_time = UNSET
        else:
            run_time = PathcompApiRunTime.from_dict(_run_time)




        pathcomp_api_call_log = cls(
            calls=calls,
            monitor=monitor,
            name=name,
            version=version,
            run_time=run_time,
        )


        pathcomp_api_call_log.additional_properties = d
        return pathcomp_api_call_log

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
