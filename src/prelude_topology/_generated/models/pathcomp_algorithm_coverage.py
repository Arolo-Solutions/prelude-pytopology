from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PathcompAlgorithmCoverage")



@_attrs_define
class PathcompAlgorithmCoverage:
    """ 
        Attributes:
            nodes_with_sid (int):
            participating_nodes (int):
            usable_links (int): UsableLinks counts adjacencies (View.UsableAdjacencies): a link usable
                in both directions counts once, a LAN member once, parallel links
                each.
            nodes_without_sid (list[str] | Unset): NodesWithoutSID names the participating nodes without a SID of the
                algorithm (they cannot be a segment endpoint), sorted.
     """

    nodes_with_sid: int
    participating_nodes: int
    usable_links: int
    nodes_without_sid: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        nodes_with_sid = self.nodes_with_sid

        participating_nodes = self.participating_nodes

        usable_links = self.usable_links

        nodes_without_sid: list[str] | Unset = UNSET
        if not isinstance(self.nodes_without_sid, Unset):
            nodes_without_sid = self.nodes_without_sid




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "nodes-with-sid": nodes_with_sid,
            "participating-nodes": participating_nodes,
            "usable-links": usable_links,
        })
        if nodes_without_sid is not UNSET:
            field_dict["nodes-without-sid"] = nodes_without_sid

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nodes_with_sid = d.pop("nodes-with-sid")

        participating_nodes = d.pop("participating-nodes")

        usable_links = d.pop("usable-links")

        nodes_without_sid = cast(list[str], d.pop("nodes-without-sid", UNSET))


        pathcomp_algorithm_coverage = cls(
            nodes_with_sid=nodes_with_sid,
            participating_nodes=participating_nodes,
            usable_links=usable_links,
            nodes_without_sid=nodes_without_sid,
        )


        pathcomp_algorithm_coverage.additional_properties = d
        return pathcomp_algorithm_coverage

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
