from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TopologySRMPLSPrefixSIDFlags")



@_attrs_define
class TopologySRMPLSPrefixSIDFlags:
    """ 
        Attributes:
            raw (int): Raw flags byte
            explicit_null (bool | Unset): Replace with explicit null before forwarding
            local (bool | Unset): SID has local significance (not global)
            mapping_server (bool | Unset): OSPF M-flag: advertised by an SR mapping server
            no_php (bool | Unset): Penultimate hop must NOT pop the label
            node_sid (bool | Unset): Prefix identifies the node (typically loopback)
            re_advertisement (bool | Unset): Prefix was redistributed from another level/area/domain
            value (bool | Unset): SID is absolute label (not index into SRGB)
     """

    raw: int
    explicit_null: bool | Unset = UNSET
    local: bool | Unset = UNSET
    mapping_server: bool | Unset = UNSET
    no_php: bool | Unset = UNSET
    node_sid: bool | Unset = UNSET
    re_advertisement: bool | Unset = UNSET
    value: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        raw = self.raw

        explicit_null = self.explicit_null

        local = self.local

        mapping_server = self.mapping_server

        no_php = self.no_php

        node_sid = self.node_sid

        re_advertisement = self.re_advertisement

        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "raw": raw,
        })
        if explicit_null is not UNSET:
            field_dict["explicit-null"] = explicit_null
        if local is not UNSET:
            field_dict["local"] = local
        if mapping_server is not UNSET:
            field_dict["mapping-server"] = mapping_server
        if no_php is not UNSET:
            field_dict["no-php"] = no_php
        if node_sid is not UNSET:
            field_dict["node-sid"] = node_sid
        if re_advertisement is not UNSET:
            field_dict["re-advertisement"] = re_advertisement
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        raw = d.pop("raw")

        explicit_null = d.pop("explicit-null", UNSET)

        local = d.pop("local", UNSET)

        mapping_server = d.pop("mapping-server", UNSET)

        no_php = d.pop("no-php", UNSET)

        node_sid = d.pop("node-sid", UNSET)

        re_advertisement = d.pop("re-advertisement", UNSET)

        value = d.pop("value", UNSET)

        topology_srmpls_prefix_sid_flags = cls(
            raw=raw,
            explicit_null=explicit_null,
            local=local,
            mapping_server=mapping_server,
            no_php=no_php,
            node_sid=node_sid,
            re_advertisement=re_advertisement,
            value=value,
        )


        topology_srmpls_prefix_sid_flags.additional_properties = d
        return topology_srmpls_prefix_sid_flags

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
