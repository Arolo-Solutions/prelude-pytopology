from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_link_ref import PathcompLinkRef





T = TypeVar("T", bound="PathcompSegmentEntry")



@_attrs_define
class PathcompSegmentEntry:
    """ 
        Attributes:
            algorithm (int | Unset):
            index (int | Unset):
            label (int | Unset):
            link (PathcompLinkRef | Unset):
            node (str | Unset):
     """

    algorithm: int | Unset = UNSET
    index: int | Unset = UNSET
    label: int | Unset = UNSET
    link: PathcompLinkRef | Unset = UNSET
    node: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_link_ref import PathcompLinkRef # noqa: PLC0415
        algorithm = self.algorithm

        index = self.index

        label = self.label

        link: dict[str, Any] | Unset = UNSET
        if not isinstance(self.link, Unset):
            link = self.link.to_dict()

        node = self.node


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if algorithm is not UNSET:
            field_dict["algorithm"] = algorithm
        if index is not UNSET:
            field_dict["index"] = index
        if label is not UNSET:
            field_dict["label"] = label
        if link is not UNSET:
            field_dict["link"] = link
        if node is not UNSET:
            field_dict["node"] = node

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_link_ref import PathcompLinkRef # noqa: PLC0415
        d = dict(src_dict)
        algorithm = d.pop("algorithm", UNSET)

        index = d.pop("index", UNSET)

        label = d.pop("label", UNSET)

        _link = d.pop("link", UNSET)
        link: PathcompLinkRef | Unset
        if isinstance(_link,  Unset):
            link = UNSET
        else:
            link = PathcompLinkRef.from_dict(_link)




        node = d.pop("node", UNSET)

        pathcomp_segment_entry = cls(
            algorithm=algorithm,
            index=index,
            label=label,
            link=link,
            node=node,
        )


        pathcomp_segment_entry.additional_properties = d
        return pathcomp_segment_entry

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
