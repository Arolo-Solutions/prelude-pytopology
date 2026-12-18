from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TopologySRv6SIDStructure")



@_attrs_define
class TopologySRv6SIDStructure:
    """ 
        Attributes:
            local_arg (int): AL - Argument Length
            local_block (int): LBL - Locator Block Length
            local_func (int): FL - Function Length
            local_node (int): LNL - Locator Node Length
     """

    local_arg: int
    local_block: int
    local_func: int
    local_node: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        local_arg = self.local_arg

        local_block = self.local_block

        local_func = self.local_func

        local_node = self.local_node


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "local-arg": local_arg,
            "local-block": local_block,
            "local-func": local_func,
            "local-node": local_node,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        local_arg = d.pop("local-arg")

        local_block = d.pop("local-block")

        local_func = d.pop("local-func")

        local_node = d.pop("local-node")

        topology_s_rv_6sid_structure = cls(
            local_arg=local_arg,
            local_block=local_block,
            local_func=local_func,
            local_node=local_node,
        )


        topology_s_rv_6sid_structure.additional_properties = d
        return topology_s_rv_6sid_structure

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
