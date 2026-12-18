from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_hop_link import PathcompHopLink
  from ..models.pathcomp_node_ref import PathcompNodeRef





T = TypeVar("T", bound="PathcompWaypointReport")



@_attrs_define
class PathcompWaypointReport:
    """ 
        Attributes:
            anchor (bool):
            at_hop (int):
            index (int):
            link (PathcompHopLink | Unset):
            node (PathcompNodeRef | Unset):
     """

    anchor: bool
    at_hop: int
    index: int
    link: PathcompHopLink | Unset = UNSET
    node: PathcompNodeRef | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_hop_link import PathcompHopLink # noqa: PLC0415
        from ..models.pathcomp_node_ref import PathcompNodeRef # noqa: PLC0415
        anchor = self.anchor

        at_hop = self.at_hop

        index = self.index

        link: dict[str, Any] | Unset = UNSET
        if not isinstance(self.link, Unset):
            link = self.link.to_dict()

        node: dict[str, Any] | Unset = UNSET
        if not isinstance(self.node, Unset):
            node = self.node.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "anchor": anchor,
            "at-hop": at_hop,
            "index": index,
        })
        if link is not UNSET:
            field_dict["link"] = link
        if node is not UNSET:
            field_dict["node"] = node

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_hop_link import PathcompHopLink # noqa: PLC0415
        from ..models.pathcomp_node_ref import PathcompNodeRef # noqa: PLC0415
        d = dict(src_dict)
        anchor = d.pop("anchor")

        at_hop = d.pop("at-hop")

        index = d.pop("index")

        _link = d.pop("link", UNSET)
        link: PathcompHopLink | Unset
        if isinstance(_link,  Unset):
            link = UNSET
        else:
            link = PathcompHopLink.from_dict(_link)




        _node = d.pop("node", UNSET)
        node: PathcompNodeRef | Unset
        if isinstance(_node,  Unset):
            node = UNSET
        else:
            node = PathcompNodeRef.from_dict(_node)




        pathcomp_waypoint_report = cls(
            anchor=anchor,
            at_hop=at_hop,
            index=index,
            link=link,
            node=node,
        )


        pathcomp_waypoint_report.additional_properties = d
        return pathcomp_waypoint_report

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
