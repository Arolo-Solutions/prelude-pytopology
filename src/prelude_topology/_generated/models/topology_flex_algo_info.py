from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_flex_algo_definition import TopologyFlexAlgoDefinition





T = TypeVar("T", bound="TopologyFlexAlgoInfo")



@_attrs_define
class TopologyFlexAlgoInfo:
    """ 
        Attributes:
            algorithms (list[int] | Unset): All SR algorithms (0, 1, 128-255)
            definitions (list[TopologyFlexAlgoDefinition] | Unset): Definitions holds the FADs the node advertises in every
                scope (spec 3.5
                P17), sorted by scope then algorithm, at most one per (scope,
                algorithm). A node NLRI replaces the FADs of its own scope only; the
                withdrawal of a scope removes them.
     """

    algorithms: list[int] | Unset = UNSET
    definitions: list[TopologyFlexAlgoDefinition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_flex_algo_definition import TopologyFlexAlgoDefinition # noqa: PLC0415
        algorithms: list[int] | Unset = UNSET
        if not isinstance(self.algorithms, Unset):
            algorithms = self.algorithms



        definitions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.definitions, Unset):
            definitions = []
            for definitions_item_data in self.definitions:
                definitions_item = definitions_item_data.to_dict()
                definitions.append(definitions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if algorithms is not UNSET:
            field_dict["algorithms"] = algorithms
        if definitions is not UNSET:
            field_dict["definitions"] = definitions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_flex_algo_definition import TopologyFlexAlgoDefinition # noqa: PLC0415
        d = dict(src_dict)
        algorithms = cast(list[int], d.pop("algorithms", UNSET))


        _definitions = d.pop("definitions", UNSET)
        definitions: list[TopologyFlexAlgoDefinition] | Unset = UNSET
        if _definitions is not UNSET:
            definitions = []
            for definitions_item_data in _definitions:
                definitions_item = TopologyFlexAlgoDefinition.from_dict(definitions_item_data)



                definitions.append(definitions_item)


        topology_flex_algo_info = cls(
            algorithms=algorithms,
            definitions=definitions,
        )


        topology_flex_algo_info.additional_properties = d
        return topology_flex_algo_info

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
