from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_usid_ref import PathcompUSIDRef





T = TypeVar("T", bound="PathcompCarrier")



@_attrs_define
class PathcompCarrier:
    """ 
        Attributes:
            address (str):
            block (str):
            usids (list[PathcompUSIDRef]):
     """

    address: str
    block: str
    usids: list[PathcompUSIDRef]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_usid_ref import PathcompUSIDRef # noqa: PLC0415
        address = self.address

        block = self.block

        usids = []
        for usids_item_data in self.usids:
            usids_item = usids_item_data.to_dict()
            usids.append(usids_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "address": address,
            "block": block,
            "usids": usids,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_usid_ref import PathcompUSIDRef # noqa: PLC0415
        d = dict(src_dict)
        address = d.pop("address")

        block = d.pop("block")

        usids = []
        _usids = d.pop("usids")
        for usids_item_data in (_usids):
            usids_item = PathcompUSIDRef.from_dict(usids_item_data)



            usids.append(usids_item)


        pathcomp_carrier = cls(
            address=address,
            block=block,
            usids=usids,
        )


        pathcomp_carrier.additional_properties = d
        return pathcomp_carrier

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
