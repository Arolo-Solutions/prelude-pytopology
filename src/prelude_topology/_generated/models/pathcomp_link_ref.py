from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompLinkRef")



@_attrs_define
class PathcompLinkRef:
    """ 
        Attributes:
            any_parallel (bool | Unset):
            key (str | Unset):
            local (str | Unset):
            local_address (str | Unset):
            remote (str | Unset):
     """

    any_parallel: bool | Unset = UNSET
    key: str | Unset = UNSET
    local: str | Unset = UNSET
    local_address: str | Unset = UNSET
    remote: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        any_parallel = self.any_parallel

        key = self.key

        local = self.local

        local_address = self.local_address

        remote = self.remote


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if any_parallel is not UNSET:
            field_dict["any-parallel"] = any_parallel
        if key is not UNSET:
            field_dict["key"] = key
        if local is not UNSET:
            field_dict["local"] = local
        if local_address is not UNSET:
            field_dict["local-address"] = local_address
        if remote is not UNSET:
            field_dict["remote"] = remote

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        any_parallel = d.pop("any-parallel", UNSET)

        key = d.pop("key", UNSET)

        local = d.pop("local", UNSET)

        local_address = d.pop("local-address", UNSET)

        remote = d.pop("remote", UNSET)

        pathcomp_link_ref = cls(
            any_parallel=any_parallel,
            key=key,
            local=local,
            local_address=local_address,
            remote=remote,
        )


        pathcomp_link_ref.additional_properties = d
        return pathcomp_link_ref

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
