from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_usid_type import PathcompUSIDType
from ..types import UNSET, Unset






T = TypeVar("T", bound="PathcompSRv6SID")



@_attrs_define
class PathcompSRv6SID:
    """ 
        Attributes:
            sid (str):
            usid (str):
            usid_type (PathcompUSIDType):
            behavior (int | Unset):
            behavior_name (str | Unset):
            protected (bool | Unset):
     """

    sid: str
    usid: str
    usid_type: PathcompUSIDType
    behavior: int | Unset = UNSET
    behavior_name: str | Unset = UNSET
    protected: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sid = self.sid

        usid = self.usid

        usid_type = self.usid_type.value

        behavior = self.behavior

        behavior_name = self.behavior_name

        protected = self.protected


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sid": sid,
            "usid": usid,
            "usid-type": usid_type,
        })
        if behavior is not UNSET:
            field_dict["behavior"] = behavior
        if behavior_name is not UNSET:
            field_dict["behavior-name"] = behavior_name
        if protected is not UNSET:
            field_dict["protected"] = protected

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sid = d.pop("sid")

        usid = d.pop("usid")

        usid_type = PathcompUSIDType(d.pop("usid-type"))




        behavior = d.pop("behavior", UNSET)

        behavior_name = d.pop("behavior-name", UNSET)

        protected = d.pop("protected", UNSET)

        pathcomp_s_rv_6sid = cls(
            sid=sid,
            usid=usid,
            usid_type=usid_type,
            behavior=behavior,
            behavior_name=behavior_name,
            protected=protected,
        )


        pathcomp_s_rv_6sid.additional_properties = d
        return pathcomp_s_rv_6sid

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
