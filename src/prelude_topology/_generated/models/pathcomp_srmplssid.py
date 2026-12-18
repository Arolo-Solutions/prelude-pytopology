from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_label_by_next_hop import PathcompLabelByNextHop





T = TypeVar("T", bound="PathcompSRMPLSSID")



@_attrs_define
class PathcompSRMPLSSID:
    """ 
        Attributes:
            index (int | Unset):
            label (int | Unset):
            labels_by_next_hop (list[PathcompLabelByNextHop] | Unset):
            protected (bool | Unset):
     """

    index: int | Unset = UNSET
    label: int | Unset = UNSET
    labels_by_next_hop: list[PathcompLabelByNextHop] | Unset = UNSET
    protected: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_label_by_next_hop import PathcompLabelByNextHop # noqa: PLC0415
        index = self.index

        label = self.label

        labels_by_next_hop: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.labels_by_next_hop, Unset):
            labels_by_next_hop = []
            for labels_by_next_hop_item_data in self.labels_by_next_hop:
                labels_by_next_hop_item = labels_by_next_hop_item_data.to_dict()
                labels_by_next_hop.append(labels_by_next_hop_item)



        protected = self.protected


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if index is not UNSET:
            field_dict["index"] = index
        if label is not UNSET:
            field_dict["label"] = label
        if labels_by_next_hop is not UNSET:
            field_dict["labels-by-next-hop"] = labels_by_next_hop
        if protected is not UNSET:
            field_dict["protected"] = protected

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_label_by_next_hop import PathcompLabelByNextHop # noqa: PLC0415
        d = dict(src_dict)
        index = d.pop("index", UNSET)

        label = d.pop("label", UNSET)

        _labels_by_next_hop = d.pop("labels-by-next-hop", UNSET)
        labels_by_next_hop: list[PathcompLabelByNextHop] | Unset = UNSET
        if _labels_by_next_hop is not UNSET:
            labels_by_next_hop = []
            for labels_by_next_hop_item_data in _labels_by_next_hop:
                labels_by_next_hop_item = PathcompLabelByNextHop.from_dict(labels_by_next_hop_item_data)



                labels_by_next_hop.append(labels_by_next_hop_item)


        protected = d.pop("protected", UNSET)

        pathcomp_srmplssid = cls(
            index=index,
            label=label,
            labels_by_next_hop=labels_by_next_hop,
            protected=protected,
        )


        pathcomp_srmplssid.additional_properties = d
        return pathcomp_srmplssid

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
