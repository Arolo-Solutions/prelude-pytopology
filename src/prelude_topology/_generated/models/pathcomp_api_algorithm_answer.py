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
  from ..models.pathcomp_api_run_time import PathcompApiRunTime





T = TypeVar("T", bound="PathcompApiAlgorithmAnswer")



@_attrs_define
class PathcompApiAlgorithmAnswer:
    """ 
        Attributes:
            atomic_path (ModelsPathAlgorithmPart):
            capabilities (list[str]): Capabilities are the dataplanes the algorithm can run on: sr-mpls,
                srv6, ip.
            changed_at (str):
            changed_by (str): ChangedBy and ChangedAt are the user and the date of the last change.
            created_at (str):
            description (str):
            display_name (str):
            enabled (bool): Enabled: a disabled algorithm cannot be run.
            monitor (bool): Monitor times every call and keeps a log of the recent calls (in
                memory, never stored).
            name (str): Name is the identifier used in requests: [a-z0-9-]+, unique, "test"
                reserved.
            parameters (list[ModelsPathAlgorithmParameter] | None): Parameters is the declaration of the algorithm's own
                parameters.
            sid_list (ModelsPathAlgorithmPart):
            version (int): Version is incremented on every save, starting at 1.
            run_time (PathcompApiRunTime | Unset):
     """

    atomic_path: ModelsPathAlgorithmPart
    capabilities: list[str]
    changed_at: str
    changed_by: str
    created_at: str
    description: str
    display_name: str
    enabled: bool
    monitor: bool
    name: str
    parameters: list[ModelsPathAlgorithmParameter] | None
    sid_list: ModelsPathAlgorithmPart
    version: int
    run_time: PathcompApiRunTime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter # noqa: PLC0415
        from ..models.models_path_algorithm_part import ModelsPathAlgorithmPart # noqa: PLC0415
        from ..models.pathcomp_api_run_time import PathcompApiRunTime # noqa: PLC0415
        atomic_path = self.atomic_path.to_dict()

        capabilities = self.capabilities



        changed_at = self.changed_at

        changed_by = self.changed_by

        created_at = self.created_at

        description = self.description

        display_name = self.display_name

        enabled = self.enabled

        monitor = self.monitor

        name = self.name

        parameters: list[dict[str, Any]] | None
        if isinstance(self.parameters, list):
            parameters = []
            for parameters_type_0_item_data in self.parameters:
                parameters_type_0_item = parameters_type_0_item_data.to_dict()
                parameters.append(parameters_type_0_item)


        else:
            parameters = self.parameters

        sid_list = self.sid_list.to_dict()

        version = self.version

        run_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_time, Unset):
            run_time = self.run_time.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "atomic-path": atomic_path,
            "capabilities": capabilities,
            "changed-at": changed_at,
            "changed-by": changed_by,
            "created-at": created_at,
            "description": description,
            "display-name": display_name,
            "enabled": enabled,
            "monitor": monitor,
            "name": name,
            "parameters": parameters,
            "sid-list": sid_list,
            "version": version,
        })
        if run_time is not UNSET:
            field_dict["run-time"] = run_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.models_path_algorithm_parameter import ModelsPathAlgorithmParameter # noqa: PLC0415
        from ..models.models_path_algorithm_part import ModelsPathAlgorithmPart # noqa: PLC0415
        from ..models.pathcomp_api_run_time import PathcompApiRunTime # noqa: PLC0415
        d = dict(src_dict)
        atomic_path = ModelsPathAlgorithmPart.from_dict(d.pop("atomic-path"))




        capabilities = cast(list[str], d.pop("capabilities"))


        changed_at = d.pop("changed-at")

        changed_by = d.pop("changed-by")

        created_at = d.pop("created-at")

        description = d.pop("description")

        display_name = d.pop("display-name")

        enabled = d.pop("enabled")

        monitor = d.pop("monitor")

        name = d.pop("name")

        def _parse_parameters(data: object) -> list[ModelsPathAlgorithmParameter] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parameters_type_0 = []
                _parameters_type_0 = data
                for parameters_type_0_item_data in (_parameters_type_0):
                    parameters_type_0_item = ModelsPathAlgorithmParameter.from_dict(parameters_type_0_item_data)



                    parameters_type_0.append(parameters_type_0_item)

                return parameters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ModelsPathAlgorithmParameter] | None, data)

        parameters = _parse_parameters(d.pop("parameters"))


        sid_list = ModelsPathAlgorithmPart.from_dict(d.pop("sid-list"))




        version = d.pop("version")

        _run_time = d.pop("run-time", UNSET)
        run_time: PathcompApiRunTime | Unset
        if isinstance(_run_time,  Unset):
            run_time = UNSET
        else:
            run_time = PathcompApiRunTime.from_dict(_run_time)




        pathcomp_api_algorithm_answer = cls(
            atomic_path=atomic_path,
            capabilities=capabilities,
            changed_at=changed_at,
            changed_by=changed_by,
            created_at=created_at,
            description=description,
            display_name=display_name,
            enabled=enabled,
            monitor=monitor,
            name=name,
            parameters=parameters,
            sid_list=sid_list,
            version=version,
            run_time=run_time,
        )


        pathcomp_api_algorithm_answer.additional_properties = d
        return pathcomp_api_algorithm_answer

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
