from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter
  from ..models.models_path_algorithm_part import ModelsPathAlgorithmPart





T = TypeVar("T", bound="PathcompApiDefinitionBody")



@_attrs_define
class PathcompApiDefinitionBody:
    """ 
        Attributes:
            capabilities (list[str]):
            atomic_path (ModelsPathAlgorithmPart | Unset):
            description (str | Unset):
            display_name (str | Unset):
            enabled (bool | Unset): Enabled is optional: absent on an update, the stored state is kept
                (7.1); absent on a create, the algorithm is created disabled.
            monitor (bool | Unset):
            name (str | Unset):
            parameters (list[ModelsPathAlgorithmParameter] | Unset):
            sid_list (ModelsPathAlgorithmPart | Unset):
     """

    capabilities: list[str]
    atomic_path: ModelsPathAlgorithmPart | Unset = UNSET
    description: str | Unset = UNSET
    display_name: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    monitor: bool | Unset = UNSET
    name: str | Unset = UNSET
    parameters: list[ModelsPathAlgorithmParameter] | Unset = UNSET
    sid_list: ModelsPathAlgorithmPart | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter # noqa: PLC0415
        from ..models.models_path_algorithm_part import ModelsPathAlgorithmPart # noqa: PLC0415
        capabilities = self.capabilities



        atomic_path: dict[str, Any] | Unset = UNSET
        if not isinstance(self.atomic_path, Unset):
            atomic_path = self.atomic_path.to_dict()

        description = self.description

        display_name = self.display_name

        enabled = self.enabled

        monitor = self.monitor

        name = self.name

        parameters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = []
            for parameters_item_data in self.parameters:
                parameters_item = parameters_item_data.to_dict()
                parameters.append(parameters_item)



        sid_list: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sid_list, Unset):
            sid_list = self.sid_list.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "capabilities": capabilities,
        })
        if atomic_path is not UNSET:
            field_dict["atomic-path"] = atomic_path
        if description is not UNSET:
            field_dict["description"] = description
        if display_name is not UNSET:
            field_dict["display-name"] = display_name
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if monitor is not UNSET:
            field_dict["monitor"] = monitor
        if name is not UNSET:
            field_dict["name"] = name
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if sid_list is not UNSET:
            field_dict["sid-list"] = sid_list

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter # noqa: PLC0415
        from ..models.models_path_algorithm_part import ModelsPathAlgorithmPart # noqa: PLC0415
        d = dict(src_dict)
        capabilities = cast(list[str], d.pop("capabilities"))


        _atomic_path = d.pop("atomic-path", UNSET)
        atomic_path: ModelsPathAlgorithmPart | Unset
        if isinstance(_atomic_path,  Unset):
            atomic_path = UNSET
        else:
            atomic_path = ModelsPathAlgorithmPart.from_dict(_atomic_path)




        description = d.pop("description", UNSET)

        display_name = d.pop("display-name", UNSET)

        enabled = d.pop("enabled", UNSET)

        monitor = d.pop("monitor", UNSET)

        name = d.pop("name", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: list[ModelsPathAlgorithmParameter] | Unset = UNSET
        if _parameters is not UNSET:
            parameters = []
            for parameters_item_data in _parameters:
                parameters_item = ModelsPathAlgorithmParameter.from_dict(parameters_item_data)



                parameters.append(parameters_item)


        _sid_list = d.pop("sid-list", UNSET)
        sid_list: ModelsPathAlgorithmPart | Unset
        if isinstance(_sid_list,  Unset):
            sid_list = UNSET
        else:
            sid_list = ModelsPathAlgorithmPart.from_dict(_sid_list)




        pathcomp_api_definition_body = cls(
            capabilities=capabilities,
            atomic_path=atomic_path,
            description=description,
            display_name=display_name,
            enabled=enabled,
            monitor=monitor,
            name=name,
            parameters=parameters,
            sid_list=sid_list,
        )


        pathcomp_api_definition_body.additional_properties = d
        return pathcomp_api_definition_body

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
