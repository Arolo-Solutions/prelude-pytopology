from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_path import PathcompPath





T = TypeVar("T", bound="PathcompECMP")



@_attrs_define
class PathcompECMP:
    """ 
        Attributes:
            branches (int):
            paths (list[PathcompPath]):
     """

    branches: int
    paths: list[PathcompPath]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_path import PathcompPath # noqa: PLC0415
        branches = self.branches

        paths = []
        for paths_item_data in self.paths:
            paths_item = paths_item_data.to_dict()
            paths.append(paths_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "branches": branches,
            "paths": paths,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_path import PathcompPath # noqa: PLC0415
        d = dict(src_dict)
        branches = d.pop("branches")

        paths = []
        _paths = d.pop("paths")
        for paths_item_data in (_paths):
            paths_item = PathcompPath.from_dict(paths_item_data)



            paths.append(paths_item)


        pathcomp_ecmp = cls(
            branches=branches,
            paths=paths,
        )


        pathcomp_ecmp.additional_properties = d
        return pathcomp_ecmp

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
