from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_metric import PathcompMetric
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_fad import PathcompFAD





T = TypeVar("T", bound="PathcompAlgorithmInfo")



@_attrs_define
class PathcompAlgorithmInfo:
    """ 
        Attributes:
            id (int):
            fads (list[PathcompFAD] | Unset):
            link_attributes (str | Unset):
            native_metric (PathcompMetric | Unset):
     """

    id: int
    fads: list[PathcompFAD] | Unset = UNSET
    link_attributes: str | Unset = UNSET
    native_metric: PathcompMetric | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_fad import PathcompFAD # noqa: PLC0415
        id = self.id

        fads: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fads, Unset):
            fads = []
            for fads_item_data in self.fads:
                fads_item = fads_item_data.to_dict()
                fads.append(fads_item)



        link_attributes = self.link_attributes

        native_metric: str | Unset = UNSET
        if not isinstance(self.native_metric, Unset):
            native_metric = self.native_metric.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if fads is not UNSET:
            field_dict["fads"] = fads
        if link_attributes is not UNSET:
            field_dict["link-attributes"] = link_attributes
        if native_metric is not UNSET:
            field_dict["native-metric"] = native_metric

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_fad import PathcompFAD # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        _fads = d.pop("fads", UNSET)
        fads: list[PathcompFAD] | Unset = UNSET
        if _fads is not UNSET:
            fads = []
            for fads_item_data in _fads:
                fads_item = PathcompFAD.from_dict(fads_item_data)



                fads.append(fads_item)


        link_attributes = d.pop("link-attributes", UNSET)

        _native_metric = d.pop("native-metric", UNSET)
        native_metric: PathcompMetric | Unset
        if isinstance(_native_metric,  Unset):
            native_metric = UNSET
        else:
            native_metric = PathcompMetric(_native_metric)




        pathcomp_algorithm_info = cls(
            id=id,
            fads=fads,
            link_attributes=link_attributes,
            native_metric=native_metric,
        )


        pathcomp_algorithm_info.additional_properties = d
        return pathcomp_algorithm_info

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
