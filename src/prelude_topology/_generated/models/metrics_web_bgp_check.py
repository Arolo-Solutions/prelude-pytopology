from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MetricsWebBGPCheck")



@_attrs_define
class MetricsWebBGPCheck:
    """ 
        Attributes:
            peers_established (int):
            peers_total (int):
            running (bool):
            status (str):
     """

    peers_established: int
    peers_total: int
    running: bool
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        peers_established = self.peers_established

        peers_total = self.peers_total

        running = self.running

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "peers_established": peers_established,
            "peers_total": peers_total,
            "running": running,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        peers_established = d.pop("peers_established")

        peers_total = d.pop("peers_total")

        running = d.pop("running")

        status = d.pop("status")

        metrics_web_bgp_check = cls(
            peers_established=peers_established,
            peers_total=peers_total,
            running=running,
            status=status,
        )


        metrics_web_bgp_check.additional_properties = d
        return metrics_web_bgp_check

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
