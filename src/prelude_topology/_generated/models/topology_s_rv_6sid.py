from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure





T = TypeVar("T", bound="TopologySRv6SID")



@_attrs_define
class TopologySRv6SID:
    """ 
        Attributes:
            algorithm (int):
            endpoint_behavior (int):
            endpoint_behavior_name (str):
            flags (int):
            locator (str): Locator is the locator prefix of the SID: the SID masked to LBL+LNL,
                or the SID itself (/128) without a structure.
            sid (str): SID is the full 128-bit SID, function and argument bits included.
            multi_topo_ids (list[int] | Unset):
            scope (str | Unset): Scope is the IGP scope of the SID NLRI (IGPScope.Label).
            sid_structure (TopologySRv6SIDStructure | Unset):
     """

    algorithm: int
    endpoint_behavior: int
    endpoint_behavior_name: str
    flags: int
    locator: str
    sid: str
    multi_topo_ids: list[int] | Unset = UNSET
    scope: str | Unset = UNSET
    sid_structure: TopologySRv6SIDStructure | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        algorithm = self.algorithm

        endpoint_behavior = self.endpoint_behavior

        endpoint_behavior_name = self.endpoint_behavior_name

        flags = self.flags

        locator = self.locator

        sid = self.sid

        multi_topo_ids: list[int] | Unset = UNSET
        if not isinstance(self.multi_topo_ids, Unset):
            multi_topo_ids = self.multi_topo_ids



        scope = self.scope

        sid_structure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sid_structure, Unset):
            sid_structure = self.sid_structure.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "endpoint-behavior": endpoint_behavior,
            "endpoint-behavior-name": endpoint_behavior_name,
            "flags": flags,
            "locator": locator,
            "sid": sid,
        })
        if multi_topo_ids is not UNSET:
            field_dict["multi-topo-ids"] = multi_topo_ids
        if scope is not UNSET:
            field_dict["scope"] = scope
        if sid_structure is not UNSET:
            field_dict["sid-structure"] = sid_structure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        endpoint_behavior = d.pop("endpoint-behavior")

        endpoint_behavior_name = d.pop("endpoint-behavior-name")

        flags = d.pop("flags")

        locator = d.pop("locator")

        sid = d.pop("sid")

        multi_topo_ids = cast(list[int], d.pop("multi-topo-ids", UNSET))


        scope = d.pop("scope", UNSET)

        _sid_structure = d.pop("sid-structure", UNSET)
        sid_structure: TopologySRv6SIDStructure | Unset
        if isinstance(_sid_structure,  Unset):
            sid_structure = UNSET
        else:
            sid_structure = TopologySRv6SIDStructure.from_dict(_sid_structure)




        topology_s_rv_6sid = cls(
            algorithm=algorithm,
            endpoint_behavior=endpoint_behavior,
            endpoint_behavior_name=endpoint_behavior_name,
            flags=flags,
            locator=locator,
            sid=sid,
            multi_topo_ids=multi_topo_ids,
            scope=scope,
            sid_structure=sid_structure,
        )


        topology_s_rv_6sid.additional_properties = d
        return topology_s_rv_6sid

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
