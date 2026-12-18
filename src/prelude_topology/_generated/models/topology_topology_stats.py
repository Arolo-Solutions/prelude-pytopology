from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologyTopologyStats")



@_attrs_define
class TopologyTopologyStats:
    """ 
        Attributes:
            last_update (str):
            link_count (int):
            node_count (int):
            prefix_count (int):
            updates_total (int):
            withdraw_total (int):
     """

    last_update: str
    link_count: int
    node_count: int
    prefix_count: int
    updates_total: int
    withdraw_total: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        last_update = self.last_update

        link_count = self.link_count

        node_count = self.node_count

        prefix_count = self.prefix_count

        updates_total = self.updates_total

        withdraw_total = self.withdraw_total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "last-update": last_update,
            "link-count": link_count,
            "node-count": node_count,
            "prefix-count": prefix_count,
            "updates-total": updates_total,
            "withdraw-total": withdraw_total,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        last_update = d.pop("last-update")

        link_count = d.pop("link-count")

        node_count = d.pop("node-count")

        prefix_count = d.pop("prefix-count")

        updates_total = d.pop("updates-total")

        withdraw_total = d.pop("withdraw-total")

        topology_topology_stats = cls(
            last_update=last_update,
            link_count=link_count,
            node_count=node_count,
            prefix_count=prefix_count,
            updates_total=updates_total,
            withdraw_total=withdraw_total,
        )


        topology_topology_stats.additional_properties = d
        return topology_topology_stats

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
