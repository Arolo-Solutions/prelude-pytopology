from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ModelsBGPPeer")



@_attrs_define
class ModelsBGPPeer:
    """ 
        Attributes:
            auth_type (str): Authentication
            connect_retry (int):
            created_at (str):
            description (str):
            enabled (bool):
            hold_time (int): Session Parameters
            id (int):
            keepalive_time (int):
            last_error (str):
            last_state_change (str):
            messages_received (int):
            messages_sent (int):
            name (str): Basic Configuration
            peer_address (str): BGP Session Configuration
            peer_as (int): Computed uint32 value used by GoBGP
            peer_port (int): Remote TCP port; 0 means the standard BGP port
            state (str): Operational State (updated by engine, not form-editable)
            updated_at (str):
            updates_received (int):
            user_peer_as (str): User input: supports 2-byte, 4-byte plain, or dotted notation
     """

    auth_type: str
    connect_retry: int
    created_at: str
    description: str
    enabled: bool
    hold_time: int
    id: int
    keepalive_time: int
    last_error: str
    last_state_change: str
    messages_received: int
    messages_sent: int
    name: str
    peer_address: str
    peer_as: int
    peer_port: int
    state: str
    updated_at: str
    updates_received: int
    user_peer_as: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        auth_type = self.auth_type

        connect_retry = self.connect_retry

        created_at = self.created_at

        description = self.description

        enabled = self.enabled

        hold_time = self.hold_time

        id = self.id

        keepalive_time = self.keepalive_time

        last_error = self.last_error

        last_state_change = self.last_state_change

        messages_received = self.messages_received

        messages_sent = self.messages_sent

        name = self.name

        peer_address = self.peer_address

        peer_as = self.peer_as

        peer_port = self.peer_port

        state = self.state

        updated_at = self.updated_at

        updates_received = self.updates_received

        user_peer_as = self.user_peer_as


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "auth-type": auth_type,
            "connect-retry": connect_retry,
            "created_at": created_at,
            "description": description,
            "enabled": enabled,
            "hold-time": hold_time,
            "id": id,
            "keepalive-time": keepalive_time,
            "last-error": last_error,
            "last-state-change": last_state_change,
            "messages-received": messages_received,
            "messages-sent": messages_sent,
            "name": name,
            "peer-address": peer_address,
            "peer-as": peer_as,
            "peer-port": peer_port,
            "state": state,
            "updated_at": updated_at,
            "updates-received": updates_received,
            "user-peer-as": user_peer_as,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auth_type = d.pop("auth-type")

        connect_retry = d.pop("connect-retry")

        created_at = d.pop("created_at")

        description = d.pop("description")

        enabled = d.pop("enabled")

        hold_time = d.pop("hold-time")

        id = d.pop("id")

        keepalive_time = d.pop("keepalive-time")

        last_error = d.pop("last-error")

        last_state_change = d.pop("last-state-change")

        messages_received = d.pop("messages-received")

        messages_sent = d.pop("messages-sent")

        name = d.pop("name")

        peer_address = d.pop("peer-address")

        peer_as = d.pop("peer-as")

        peer_port = d.pop("peer-port")

        state = d.pop("state")

        updated_at = d.pop("updated_at")

        updates_received = d.pop("updates-received")

        user_peer_as = d.pop("user-peer-as")

        models_bgp_peer = cls(
            auth_type=auth_type,
            connect_retry=connect_retry,
            created_at=created_at,
            description=description,
            enabled=enabled,
            hold_time=hold_time,
            id=id,
            keepalive_time=keepalive_time,
            last_error=last_error,
            last_state_change=last_state_change,
            messages_received=messages_received,
            messages_sent=messages_sent,
            name=name,
            peer_address=peer_address,
            peer_as=peer_as,
            peer_port=peer_port,
            state=state,
            updated_at=updated_at,
            updates_received=updates_received,
            user_peer_as=user_peer_as,
        )


        models_bgp_peer.additional_properties = d
        return models_bgp_peer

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
