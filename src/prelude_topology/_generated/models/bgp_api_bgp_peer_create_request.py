from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BgpApiBGPPeerCreateRequest")



@_attrs_define
class BgpApiBGPPeerCreateRequest:
    """ 
        Attributes:
            name (str):
            peer_address (str): IPv4 or IPv6
            user_peer_as (str): UserPeerAS is the peer AS: plain (65000), 4-byte (65536) or dotted (1.0).
            auth_password (str | Unset): AuthPassword is required when AuthType is md5 (stored encrypted).
            auth_type (str | Unset): AuthType is "none" or "md5"; absent, none.
            connect_retry (int | Unset): seconds
            description (str | Unset):
            enabled (bool | Unset): Enabled starts the session; absent, false (peer disabled).
            hold_time (int | Unset): seconds, at least 3
            keepalive_time (int | Unset): seconds, at most hold-time / 3
            peer_port (int | Unset): PeerPort is the remote TCP port; absent or 0, the standard port 179.
     """

    name: str
    peer_address: str
    user_peer_as: str
    auth_password: str | Unset = UNSET
    auth_type: str | Unset = UNSET
    connect_retry: int | Unset = UNSET
    description: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    hold_time: int | Unset = UNSET
    keepalive_time: int | Unset = UNSET
    peer_port: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        peer_address = self.peer_address

        user_peer_as = self.user_peer_as

        auth_password = self.auth_password

        auth_type = self.auth_type

        connect_retry = self.connect_retry

        description = self.description

        enabled = self.enabled

        hold_time = self.hold_time

        keepalive_time = self.keepalive_time

        peer_port = self.peer_port


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "peer-address": peer_address,
            "user-peer-as": user_peer_as,
        })
        if auth_password is not UNSET:
            field_dict["auth-password"] = auth_password
        if auth_type is not UNSET:
            field_dict["auth-type"] = auth_type
        if connect_retry is not UNSET:
            field_dict["connect-retry"] = connect_retry
        if description is not UNSET:
            field_dict["description"] = description
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if hold_time is not UNSET:
            field_dict["hold-time"] = hold_time
        if keepalive_time is not UNSET:
            field_dict["keepalive-time"] = keepalive_time
        if peer_port is not UNSET:
            field_dict["peer-port"] = peer_port

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        peer_address = d.pop("peer-address")

        user_peer_as = d.pop("user-peer-as")

        auth_password = d.pop("auth-password", UNSET)

        auth_type = d.pop("auth-type", UNSET)

        connect_retry = d.pop("connect-retry", UNSET)

        description = d.pop("description", UNSET)

        enabled = d.pop("enabled", UNSET)

        hold_time = d.pop("hold-time", UNSET)

        keepalive_time = d.pop("keepalive-time", UNSET)

        peer_port = d.pop("peer-port", UNSET)

        bgp_api_bgp_peer_create_request = cls(
            name=name,
            peer_address=peer_address,
            user_peer_as=user_peer_as,
            auth_password=auth_password,
            auth_type=auth_type,
            connect_retry=connect_retry,
            description=description,
            enabled=enabled,
            hold_time=hold_time,
            keepalive_time=keepalive_time,
            peer_port=peer_port,
        )


        bgp_api_bgp_peer_create_request.additional_properties = d
        return bgp_api_bgp_peer_create_request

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
