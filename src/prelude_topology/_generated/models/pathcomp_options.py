from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_adjacency_protection import PathcompAdjacencyProtection
from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompOptions")



@_attrs_define
class PathcompOptions:
    """ 
        Attributes:
            adjacency_protection (PathcompAdjacencyProtection | Unset):
            atomic_path (bool | Unset):
            max_ecmp_paths (int | Unset):
            max_segments (int | Unset):
            strict_path (bool | Unset):
     """

    adjacency_protection: PathcompAdjacencyProtection | Unset = UNSET
    atomic_path: bool | Unset = UNSET
    max_ecmp_paths: int | Unset = UNSET
    max_segments: int | Unset = UNSET
    strict_path: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        adjacency_protection: str | Unset = UNSET
        if not isinstance(self.adjacency_protection, Unset):
            adjacency_protection = self.adjacency_protection.value


        atomic_path = self.atomic_path

        max_ecmp_paths = self.max_ecmp_paths

        max_segments = self.max_segments

        strict_path = self.strict_path


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if adjacency_protection is not UNSET:
            field_dict["adjacency-protection"] = adjacency_protection
        if atomic_path is not UNSET:
            field_dict["atomic-path"] = atomic_path
        if max_ecmp_paths is not UNSET:
            field_dict["max-ecmp-paths"] = max_ecmp_paths
        if max_segments is not UNSET:
            field_dict["max-segments"] = max_segments
        if strict_path is not UNSET:
            field_dict["strict-path"] = strict_path

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _adjacency_protection = d.pop("adjacency-protection", UNSET)
        adjacency_protection: PathcompAdjacencyProtection | Unset
        if isinstance(_adjacency_protection,  Unset):
            adjacency_protection = UNSET
        else:
            adjacency_protection = PathcompAdjacencyProtection(_adjacency_protection)




        atomic_path = d.pop("atomic-path", UNSET)

        max_ecmp_paths = d.pop("max-ecmp-paths", UNSET)

        max_segments = d.pop("max-segments", UNSET)

        strict_path = d.pop("strict-path", UNSET)

        pathcomp_options = cls(
            adjacency_protection=adjacency_protection,
            atomic_path=atomic_path,
            max_ecmp_paths=max_ecmp_paths,
            max_segments=max_segments,
            strict_path=strict_path,
        )


        pathcomp_options.additional_properties = d
        return pathcomp_options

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
