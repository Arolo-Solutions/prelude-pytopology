from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_part import PathcompPart
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PathcompCustomAlgorithmRun")



@_attrs_define
class PathcompCustomAlgorithmRun:
    """ 
        Attributes:
            duration_us (int):
            name (str):
            parts_run (list[PathcompPart]):
            steps (int):
            version (int | Unset):
     """

    duration_us: int
    name: str
    parts_run: list[PathcompPart]
    steps: int
    version: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        duration_us = self.duration_us

        name = self.name

        parts_run = []
        for parts_run_item_data in self.parts_run:
            parts_run_item = parts_run_item_data.value
            parts_run.append(parts_run_item)



        steps = self.steps

        version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "duration-us": duration_us,
            "name": name,
            "parts-run": parts_run,
            "steps": steps,
        })
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        duration_us = d.pop("duration-us")

        name = d.pop("name")

        parts_run = []
        _parts_run = d.pop("parts-run")
        for parts_run_item_data in (_parts_run):
            parts_run_item = PathcompPart(parts_run_item_data)



            parts_run.append(parts_run_item)


        steps = d.pop("steps")

        version = d.pop("version", UNSET)

        pathcomp_custom_algorithm_run = cls(
            duration_us=duration_us,
            name=name,
            parts_run=parts_run,
            steps=steps,
            version=version,
        )


        pathcomp_custom_algorithm_run.additional_properties = d
        return pathcomp_custom_algorithm_run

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
