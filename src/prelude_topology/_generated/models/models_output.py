from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ModelsOutput")



@_attrs_define
class ModelsOutput:
    """ 
        Attributes:
            ca_cert_path (str):
            connected_at (None | str): null until the first connection
            connection_url (str): Connection
            created_at (str):
            description (str):
            enabled (bool):
            id (int):
            last_error (str):
            last_state_change (str):
            name (str): Configuration
            nats_nkey_public (str): Public key for display
            state (str): State (managed by connection manager)
            type_ (str):
            updated_at (str):
            use_tls (bool):
     """

    ca_cert_path: str
    connected_at: None | str
    connection_url: str
    created_at: str
    description: str
    enabled: bool
    id: int
    last_error: str
    last_state_change: str
    name: str
    nats_nkey_public: str
    state: str
    type_: str
    updated_at: str
    use_tls: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ca_cert_path = self.ca_cert_path

        connected_at: None | str
        connected_at = self.connected_at

        connection_url = self.connection_url

        created_at = self.created_at

        description = self.description

        enabled = self.enabled

        id = self.id

        last_error = self.last_error

        last_state_change = self.last_state_change

        name = self.name

        nats_nkey_public = self.nats_nkey_public

        state = self.state

        type_ = self.type_

        updated_at = self.updated_at

        use_tls = self.use_tls


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ca-cert-path": ca_cert_path,
            "connected-at": connected_at,
            "connection-url": connection_url,
            "created_at": created_at,
            "description": description,
            "enabled": enabled,
            "id": id,
            "last-error": last_error,
            "last-state-change": last_state_change,
            "name": name,
            "nats-nkey-public": nats_nkey_public,
            "state": state,
            "type": type_,
            "updated_at": updated_at,
            "use-tls": use_tls,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ca_cert_path = d.pop("ca-cert-path")

        def _parse_connected_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connected_at = _parse_connected_at(d.pop("connected-at"))


        connection_url = d.pop("connection-url")

        created_at = d.pop("created_at")

        description = d.pop("description")

        enabled = d.pop("enabled")

        id = d.pop("id")

        last_error = d.pop("last-error")

        last_state_change = d.pop("last-state-change")

        name = d.pop("name")

        nats_nkey_public = d.pop("nats-nkey-public")

        state = d.pop("state")

        type_ = d.pop("type")

        updated_at = d.pop("updated_at")

        use_tls = d.pop("use-tls")

        models_output = cls(
            ca_cert_path=ca_cert_path,
            connected_at=connected_at,
            connection_url=connection_url,
            created_at=created_at,
            description=description,
            enabled=enabled,
            id=id,
            last_error=last_error,
            last_state_change=last_state_change,
            name=name,
            nats_nkey_public=nats_nkey_public,
            state=state,
            type_=type_,
            updated_at=updated_at,
            use_tls=use_tls,
        )


        models_output.additional_properties = d
        return models_output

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
