from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OutputApiOutputCreateRequest")



@_attrs_define
class OutputApiOutputCreateRequest:
    """ 
        Attributes:
            connection_url (str): ConnectionURL is the server URL, nats://host:port for NATS.
            name (str):
            type_ (str): Type is the output type: "nats", the only one.
            ca_cert_path (str | Unset):
            description (str | Unset):
            enabled (bool | Unset): Enabled connects the output; absent, false (output disabled).
            nkey_seed (str | Unset): NkeySeed is the NATS nKey seed (stored encrypted); the public key is
                derived from it.
            use_tls (bool | Unset):
     """

    connection_url: str
    name: str
    type_: str
    ca_cert_path: str | Unset = UNSET
    description: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    nkey_seed: str | Unset = UNSET
    use_tls: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        connection_url = self.connection_url

        name = self.name

        type_ = self.type_

        ca_cert_path = self.ca_cert_path

        description = self.description

        enabled = self.enabled

        nkey_seed = self.nkey_seed

        use_tls = self.use_tls


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "connection-url": connection_url,
            "name": name,
            "type": type_,
        })
        if ca_cert_path is not UNSET:
            field_dict["ca-cert-path"] = ca_cert_path
        if description is not UNSET:
            field_dict["description"] = description
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if nkey_seed is not UNSET:
            field_dict["nkey-seed"] = nkey_seed
        if use_tls is not UNSET:
            field_dict["use-tls"] = use_tls

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_url = d.pop("connection-url")

        name = d.pop("name")

        type_ = d.pop("type")

        ca_cert_path = d.pop("ca-cert-path", UNSET)

        description = d.pop("description", UNSET)

        enabled = d.pop("enabled", UNSET)

        nkey_seed = d.pop("nkey-seed", UNSET)

        use_tls = d.pop("use-tls", UNSET)

        output_api_output_create_request = cls(
            connection_url=connection_url,
            name=name,
            type_=type_,
            ca_cert_path=ca_cert_path,
            description=description,
            enabled=enabled,
            nkey_seed=nkey_seed,
            use_tls=use_tls,
        )


        output_api_output_create_request.additional_properties = d
        return output_api_output_create_request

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
