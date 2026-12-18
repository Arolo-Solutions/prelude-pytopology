from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_origin import PathcompOrigin
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_cost import PathcompCost
  from ..models.pathcomp_hop import PathcompHop





T = TypeVar("T", bound="PathcompPath")



@_attrs_define
class PathcompPath:
    """ 
        Attributes:
            hops (list[PathcompHop]):
            cost (PathcompCost | Unset):
            origin (PathcompOrigin | Unset):
     """

    hops: list[PathcompHop]
    cost: PathcompCost | Unset = UNSET
    origin: PathcompOrigin | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_cost import PathcompCost # noqa: PLC0415
        from ..models.pathcomp_hop import PathcompHop # noqa: PLC0415
        hops = []
        for hops_item_data in self.hops:
            hops_item = hops_item_data.to_dict()
            hops.append(hops_item)



        cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost, Unset):
            cost = self.cost.to_dict()

        origin: str | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hops": hops,
        })
        if cost is not UNSET:
            field_dict["cost"] = cost
        if origin is not UNSET:
            field_dict["origin"] = origin

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_cost import PathcompCost # noqa: PLC0415
        from ..models.pathcomp_hop import PathcompHop # noqa: PLC0415
        d = dict(src_dict)
        hops = []
        _hops = d.pop("hops")
        for hops_item_data in (_hops):
            hops_item = PathcompHop.from_dict(hops_item_data)



            hops.append(hops_item)


        _cost = d.pop("cost", UNSET)
        cost: PathcompCost | Unset
        if isinstance(_cost,  Unset):
            cost = UNSET
        else:
            cost = PathcompCost.from_dict(_cost)




        _origin = d.pop("origin", UNSET)
        origin: PathcompOrigin | Unset
        if isinstance(_origin,  Unset):
            origin = UNSET
        else:
            origin = PathcompOrigin(_origin)




        pathcomp_path = cls(
            hops=hops,
            cost=cost,
            origin=origin,
        )


        pathcomp_path.additional_properties = d
        return pathcomp_path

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
