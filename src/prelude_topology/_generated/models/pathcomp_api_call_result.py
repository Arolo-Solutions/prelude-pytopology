from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_metrics import PathcompMetrics





T = TypeVar("T", bound="PathcompApiCallResult")



@_attrs_define
class PathcompApiCallResult:
    """ 
        Attributes:
            hops (int):
            carriers (list[str] | Unset):
            cost (PathcompMetrics | Unset):
            labels (list[int] | Unset):
            paths (int | Unset):
            segments (int | Unset):
     """

    hops: int
    carriers: list[str] | Unset = UNSET
    cost: PathcompMetrics | Unset = UNSET
    labels: list[int] | Unset = UNSET
    paths: int | Unset = UNSET
    segments: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_metrics import PathcompMetrics # noqa: PLC0415
        hops = self.hops

        carriers: list[str] | Unset = UNSET
        if not isinstance(self.carriers, Unset):
            carriers = self.carriers



        cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost, Unset):
            cost = self.cost.to_dict()

        labels: list[int] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels



        paths = self.paths

        segments = self.segments


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hops": hops,
        })
        if carriers is not UNSET:
            field_dict["carriers"] = carriers
        if cost is not UNSET:
            field_dict["cost"] = cost
        if labels is not UNSET:
            field_dict["labels"] = labels
        if paths is not UNSET:
            field_dict["paths"] = paths
        if segments is not UNSET:
            field_dict["segments"] = segments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_metrics import PathcompMetrics # noqa: PLC0415
        d = dict(src_dict)
        hops = d.pop("hops")

        carriers = cast(list[str], d.pop("carriers", UNSET))


        _cost = d.pop("cost", UNSET)
        cost: PathcompMetrics | Unset
        if isinstance(_cost,  Unset):
            cost = UNSET
        else:
            cost = PathcompMetrics.from_dict(_cost)




        labels = cast(list[int], d.pop("labels", UNSET))


        paths = d.pop("paths", UNSET)

        segments = d.pop("segments", UNSET)

        pathcomp_api_call_result = cls(
            hops=hops,
            carriers=carriers,
            cost=cost,
            labels=labels,
            paths=paths,
            segments=segments,
        )


        pathcomp_api_call_result.additional_properties = d
        return pathcomp_api_call_result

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
