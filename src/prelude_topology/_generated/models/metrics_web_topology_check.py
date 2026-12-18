from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MetricsWebTopologyCheck")



@_attrs_define
class MetricsWebTopologyCheck:
    """ 
        Attributes:
            domains (int):
            links (int):
            nodes (int):
            running (bool):
            status (str):
     """

    domains: int
    links: int
    nodes: int
    running: bool
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        domains = self.domains

        links = self.links

        nodes = self.nodes

        running = self.running

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domains": domains,
            "links": links,
            "nodes": nodes,
            "running": running,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domains = d.pop("domains")

        links = d.pop("links")

        nodes = d.pop("nodes")

        running = d.pop("running")

        status = d.pop("status")

        metrics_web_topology_check = cls(
            domains=domains,
            links=links,
            nodes=nodes,
            running=running,
            status=status,
        )


        metrics_web_topology_check.additional_properties = d
        return metrics_web_topology_check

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
