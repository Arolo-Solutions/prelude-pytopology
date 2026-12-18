from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_dataplane import PathcompDataplane
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_api_call_request_parameters import PathcompApiCallRequestParameters
  from ..models.pathcomp_options import PathcompOptions





T = TypeVar("T", bound="PathcompApiCallRequest")



@_attrs_define
class PathcompApiCallRequest:
    """ 
        Attributes:
            dataplane (PathcompDataplane):
            destination (str):
            parameters (PathcompApiCallRequestParameters):
            source (str):
            options (PathcompOptions | Unset):
     """

    dataplane: PathcompDataplane
    destination: str
    parameters: PathcompApiCallRequestParameters
    source: str
    options: PathcompOptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_api_call_request_parameters import PathcompApiCallRequestParameters # noqa: PLC0415
        from ..models.pathcomp_options import PathcompOptions # noqa: PLC0415
        dataplane = self.dataplane.value

        destination = self.destination

        parameters = self.parameters.to_dict()

        source = self.source

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "dataplane": dataplane,
            "destination": destination,
            "parameters": parameters,
            "source": source,
        })
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_api_call_request_parameters import PathcompApiCallRequestParameters # noqa: PLC0415
        from ..models.pathcomp_options import PathcompOptions # noqa: PLC0415
        d = dict(src_dict)
        dataplane = PathcompDataplane(d.pop("dataplane"))




        destination = d.pop("destination")

        parameters = PathcompApiCallRequestParameters.from_dict(d.pop("parameters"))




        source = d.pop("source")

        _options = d.pop("options", UNSET)
        options: PathcompOptions | Unset
        if isinstance(_options,  Unset):
            options = UNSET
        else:
            options = PathcompOptions.from_dict(_options)




        pathcomp_api_call_request = cls(
            dataplane=dataplane,
            destination=destination,
            parameters=parameters,
            source=source,
            options=options,
        )


        pathcomp_api_call_request.additional_properties = d
        return pathcomp_api_call_request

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
