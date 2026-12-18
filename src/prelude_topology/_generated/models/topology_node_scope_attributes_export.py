from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_node_flags import TopologyNodeFlags





T = TypeVar("T", bound="TopologyNodeScopeAttributesExport")



@_attrs_define
class TopologyNodeScopeAttributesExport:
    """ 
        Attributes:
            scope (str):
            node_flags (TopologyNodeFlags | Unset):
            sr_algorithms (list[int] | Unset):
     """

    scope: str
    node_flags: TopologyNodeFlags | Unset = UNSET
    sr_algorithms: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_node_flags import TopologyNodeFlags # noqa: PLC0415
        scope = self.scope

        node_flags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.node_flags, Unset):
            node_flags = self.node_flags.to_dict()

        sr_algorithms: list[int] | Unset = UNSET
        if not isinstance(self.sr_algorithms, Unset):
            sr_algorithms = self.sr_algorithms




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "scope": scope,
        })
        if node_flags is not UNSET:
            field_dict["node-flags"] = node_flags
        if sr_algorithms is not UNSET:
            field_dict["sr-algorithms"] = sr_algorithms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_node_flags import TopologyNodeFlags # noqa: PLC0415
        d = dict(src_dict)
        scope = d.pop("scope")

        _node_flags = d.pop("node-flags", UNSET)
        node_flags: TopologyNodeFlags | Unset
        if isinstance(_node_flags,  Unset):
            node_flags = UNSET
        else:
            node_flags = TopologyNodeFlags.from_dict(_node_flags)




        sr_algorithms = cast(list[int], d.pop("sr-algorithms", UNSET))


        topology_node_scope_attributes_export = cls(
            scope=scope,
            node_flags=node_flags,
            sr_algorithms=sr_algorithms,
        )


        topology_node_scope_attributes_export.additional_properties = d
        return topology_node_scope_attributes_export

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
