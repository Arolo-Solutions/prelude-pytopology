from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metrics_web_health_checks import MetricsWebHealthChecks





T = TypeVar("T", bound="MetricsWebHealthResponse")



@_attrs_define
class MetricsWebHealthResponse:
    """ 
        Attributes:
            service (str):
            status (str):
            timestamp (str):
            uptime_seconds (int):
            checks (MetricsWebHealthChecks | Unset):
            commit (str | Unset):
            version (str | Unset):
     """

    service: str
    status: str
    timestamp: str
    uptime_seconds: int
    checks: MetricsWebHealthChecks | Unset = UNSET
    commit: str | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metrics_web_health_checks import MetricsWebHealthChecks # noqa: PLC0415
        service = self.service

        status = self.status

        timestamp = self.timestamp

        uptime_seconds = self.uptime_seconds

        checks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        commit = self.commit

        version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "service": service,
            "status": status,
            "timestamp": timestamp,
            "uptime_seconds": uptime_seconds,
        })
        if checks is not UNSET:
            field_dict["checks"] = checks
        if commit is not UNSET:
            field_dict["commit"] = commit
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metrics_web_health_checks import MetricsWebHealthChecks # noqa: PLC0415
        d = dict(src_dict)
        service = d.pop("service")

        status = d.pop("status")

        timestamp = d.pop("timestamp")

        uptime_seconds = d.pop("uptime_seconds")

        _checks = d.pop("checks", UNSET)
        checks: MetricsWebHealthChecks | Unset
        if isinstance(_checks,  Unset):
            checks = UNSET
        else:
            checks = MetricsWebHealthChecks.from_dict(_checks)




        commit = d.pop("commit", UNSET)

        version = d.pop("version", UNSET)

        metrics_web_health_response = cls(
            service=service,
            status=status,
            timestamp=timestamp,
            uptime_seconds=uptime_seconds,
            checks=checks,
            commit=commit,
            version=version,
        )


        metrics_web_health_response.additional_properties = d
        return metrics_web_health_response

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
