from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PathcompConstraintReport")



@_attrs_define
class PathcompConstraintReport:
    """ 
        Attributes:
            applied (list[str]):
            pruned_links (int):
     """

    applied: list[str]
    pruned_links: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        applied = self.applied



        pruned_links = self.pruned_links


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "applied": applied,
            "pruned-links": pruned_links,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        applied = cast(list[str], d.pop("applied"))


        pruned_links = d.pop("pruned-links")

        pathcomp_constraint_report = cls(
            applied=applied,
            pruned_links=pruned_links,
        )


        pathcomp_constraint_report.additional_properties = d
        return pathcomp_constraint_report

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
