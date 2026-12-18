from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_carrier import PathcompCarrier





T = TypeVar("T", bound="PathcompUSIDEncoding")



@_attrs_define
class PathcompUSIDEncoding:
    """ 
        Attributes:
            carriers (list[PathcompCarrier]):
            format_ (str):
     """

    carriers: list[PathcompCarrier]
    format_: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_carrier import PathcompCarrier # noqa: PLC0415
        carriers = []
        for carriers_item_data in self.carriers:
            carriers_item = carriers_item_data.to_dict()
            carriers.append(carriers_item)



        format_ = self.format_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "carriers": carriers,
            "format": format_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_carrier import PathcompCarrier # noqa: PLC0415
        d = dict(src_dict)
        carriers = []
        _carriers = d.pop("carriers")
        for carriers_item_data in (_carriers):
            carriers_item = PathcompCarrier.from_dict(carriers_item_data)



            carriers.append(carriers_item)


        format_ = d.pop("format")

        pathcomp_usid_encoding = cls(
            carriers=carriers,
            format_=format_,
        )


        pathcomp_usid_encoding.additional_properties = d
        return pathcomp_usid_encoding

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
