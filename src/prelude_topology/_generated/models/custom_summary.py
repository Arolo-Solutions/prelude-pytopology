from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.custom_part_summary import CustomPartSummary
  from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter





T = TypeVar("T", bound="CustomSummary")



@_attrs_define
class CustomSummary:
    """ 
        Attributes:
            atomic_path (CustomPartSummary):
            capabilities (list[str]):
            description (str):
            display_name (str):
            name (str):
            parameters (list[ModelsPathAlgorithmParameter]):
            sid_list (CustomPartSummary):
            version (int):
     """

    atomic_path: CustomPartSummary
    capabilities: list[str]
    description: str
    display_name: str
    name: str
    parameters: list[ModelsPathAlgorithmParameter]
    sid_list: CustomPartSummary
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_part_summary import CustomPartSummary # noqa: PLC0415
        from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter # noqa: PLC0415
        atomic_path = self.atomic_path.to_dict()

        capabilities = self.capabilities



        description = self.description

        display_name = self.display_name

        name = self.name

        parameters = []
        for parameters_item_data in self.parameters:
            parameters_item = parameters_item_data.to_dict()
            parameters.append(parameters_item)



        sid_list = self.sid_list.to_dict()

        version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "atomic-path": atomic_path,
            "capabilities": capabilities,
            "description": description,
            "display-name": display_name,
            "name": name,
            "parameters": parameters,
            "sid-list": sid_list,
            "version": version,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_part_summary import CustomPartSummary # noqa: PLC0415
        from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter # noqa: PLC0415
        d = dict(src_dict)
        atomic_path = CustomPartSummary.from_dict(d.pop("atomic-path"))




        capabilities = cast(list[str], d.pop("capabilities"))


        description = d.pop("description")

        display_name = d.pop("display-name")

        name = d.pop("name")

        parameters = []
        _parameters = d.pop("parameters")
        for parameters_item_data in (_parameters):
            parameters_item = ModelsPathAlgorithmParameter.from_dict(parameters_item_data)



            parameters.append(parameters_item)


        sid_list = CustomPartSummary.from_dict(d.pop("sid-list"))




        version = d.pop("version")

        custom_summary = cls(
            atomic_path=atomic_path,
            capabilities=capabilities,
            description=description,
            display_name=display_name,
            name=name,
            parameters=parameters,
            sid_list=sid_list,
            version=version,
        )


        custom_summary.additional_properties = d
        return custom_summary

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
