from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure





T = TypeVar("T", bound="TopologySRv6EndXSID")



@_attrs_define
class TopologySRv6EndXSID:
    """ 
        Attributes:
            algorithm (int):
            endpoint_behavior (int):
            endpoint_behavior_name (str):
            protected (bool):
            sid (str):
            sid_structure (TopologySRv6SIDStructure):
            weight (int):
     """

    algorithm: int
    endpoint_behavior: int
    endpoint_behavior_name: str
    protected: bool
    sid: str
    sid_structure: TopologySRv6SIDStructure
    weight: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        algorithm = self.algorithm

        endpoint_behavior = self.endpoint_behavior

        endpoint_behavior_name = self.endpoint_behavior_name

        protected = self.protected

        sid = self.sid

        sid_structure = self.sid_structure.to_dict()

        weight = self.weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "endpoint-behavior": endpoint_behavior,
            "endpoint-behavior-name": endpoint_behavior_name,
            "protected": protected,
            "sid": sid,
            "sid-structure": sid_structure,
            "weight": weight,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.topology_s_rv_6sid_structure import TopologySRv6SIDStructure # noqa: PLC0415
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        endpoint_behavior = d.pop("endpoint-behavior")

        endpoint_behavior_name = d.pop("endpoint-behavior-name")

        protected = d.pop("protected")

        sid = d.pop("sid")

        sid_structure = TopologySRv6SIDStructure.from_dict(d.pop("sid-structure"))




        weight = d.pop("weight")

        topology_s_rv_6_end_xsid = cls(
            algorithm=algorithm,
            endpoint_behavior=endpoint_behavior,
            endpoint_behavior_name=endpoint_behavior_name,
            protected=protected,
            sid=sid,
            sid_structure=sid_structure,
            weight=weight,
        )


        topology_s_rv_6_end_xsid.additional_properties = d
        return topology_s_rv_6_end_xsid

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
