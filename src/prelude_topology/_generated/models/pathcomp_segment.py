from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_segment_type import PathcompSegmentType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_interpretation import PathcompInterpretation
  from ..models.pathcomp_s_rv_6sid import PathcompSRv6SID
  from ..models.pathcomp_segment_input import PathcompSegmentInput
  from ..models.pathcomp_srmplssid import PathcompSRMPLSSID





T = TypeVar("T", bound="PathcompSegment")



@_attrs_define
class PathcompSegment:
    """ 
        Attributes:
            position (int):
            type_ (PathcompSegmentType):
            algorithm (int | Unset):
            domain (str | Unset):
            epe (str | Unset):
            from_hop (int | Unset):
            input_ (PathcompSegmentInput | Unset):
            interpretation (PathcompInterpretation | Unset):
            link_key (str | Unset):
            local_to_headend (bool | Unset):
            name (str | Unset):
            node_key (str | Unset):
            processed_at (str | Unset):
            sr_mpls (PathcompSRMPLSSID | Unset):
            srv6 (PathcompSRv6SID | Unset):
            to_hop (int | Unset):
     """

    position: int
    type_: PathcompSegmentType
    algorithm: int | Unset = UNSET
    domain: str | Unset = UNSET
    epe: str | Unset = UNSET
    from_hop: int | Unset = UNSET
    input_: PathcompSegmentInput | Unset = UNSET
    interpretation: PathcompInterpretation | Unset = UNSET
    link_key: str | Unset = UNSET
    local_to_headend: bool | Unset = UNSET
    name: str | Unset = UNSET
    node_key: str | Unset = UNSET
    processed_at: str | Unset = UNSET
    sr_mpls: PathcompSRMPLSSID | Unset = UNSET
    srv6: PathcompSRv6SID | Unset = UNSET
    to_hop: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_interpretation import PathcompInterpretation # noqa: PLC0415
        from ..models.pathcomp_s_rv_6sid import PathcompSRv6SID # noqa: PLC0415
        from ..models.pathcomp_segment_input import PathcompSegmentInput # noqa: PLC0415
        from ..models.pathcomp_srmplssid import PathcompSRMPLSSID # noqa: PLC0415
        position = self.position

        type_ = self.type_.value

        algorithm = self.algorithm

        domain = self.domain

        epe = self.epe

        from_hop = self.from_hop

        input_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = self.input_.to_dict()

        interpretation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interpretation, Unset):
            interpretation = self.interpretation.to_dict()

        link_key = self.link_key

        local_to_headend = self.local_to_headend

        name = self.name

        node_key = self.node_key

        processed_at = self.processed_at

        sr_mpls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sr_mpls, Unset):
            sr_mpls = self.sr_mpls.to_dict()

        srv6: dict[str, Any] | Unset = UNSET
        if not isinstance(self.srv6, Unset):
            srv6 = self.srv6.to_dict()

        to_hop = self.to_hop


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "position": position,
            "type": type_,
        })
        if algorithm is not UNSET:
            field_dict["algorithm"] = algorithm
        if domain is not UNSET:
            field_dict["domain"] = domain
        if epe is not UNSET:
            field_dict["epe"] = epe
        if from_hop is not UNSET:
            field_dict["from-hop"] = from_hop
        if input_ is not UNSET:
            field_dict["input"] = input_
        if interpretation is not UNSET:
            field_dict["interpretation"] = interpretation
        if link_key is not UNSET:
            field_dict["link-key"] = link_key
        if local_to_headend is not UNSET:
            field_dict["local-to-headend"] = local_to_headend
        if name is not UNSET:
            field_dict["name"] = name
        if node_key is not UNSET:
            field_dict["node-key"] = node_key
        if processed_at is not UNSET:
            field_dict["processed-at"] = processed_at
        if sr_mpls is not UNSET:
            field_dict["sr-mpls"] = sr_mpls
        if srv6 is not UNSET:
            field_dict["srv6"] = srv6
        if to_hop is not UNSET:
            field_dict["to-hop"] = to_hop

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_interpretation import PathcompInterpretation # noqa: PLC0415
        from ..models.pathcomp_s_rv_6sid import PathcompSRv6SID # noqa: PLC0415
        from ..models.pathcomp_segment_input import PathcompSegmentInput # noqa: PLC0415
        from ..models.pathcomp_srmplssid import PathcompSRMPLSSID # noqa: PLC0415
        d = dict(src_dict)
        position = d.pop("position")

        type_ = PathcompSegmentType(d.pop("type"))




        algorithm = d.pop("algorithm", UNSET)

        domain = d.pop("domain", UNSET)

        epe = d.pop("epe", UNSET)

        from_hop = d.pop("from-hop", UNSET)

        _input_ = d.pop("input", UNSET)
        input_: PathcompSegmentInput | Unset
        if isinstance(_input_,  Unset):
            input_ = UNSET
        else:
            input_ = PathcompSegmentInput.from_dict(_input_)




        _interpretation = d.pop("interpretation", UNSET)
        interpretation: PathcompInterpretation | Unset
        if isinstance(_interpretation,  Unset):
            interpretation = UNSET
        else:
            interpretation = PathcompInterpretation.from_dict(_interpretation)




        link_key = d.pop("link-key", UNSET)

        local_to_headend = d.pop("local-to-headend", UNSET)

        name = d.pop("name", UNSET)

        node_key = d.pop("node-key", UNSET)

        processed_at = d.pop("processed-at", UNSET)

        _sr_mpls = d.pop("sr-mpls", UNSET)
        sr_mpls: PathcompSRMPLSSID | Unset
        if isinstance(_sr_mpls,  Unset):
            sr_mpls = UNSET
        else:
            sr_mpls = PathcompSRMPLSSID.from_dict(_sr_mpls)




        _srv6 = d.pop("srv6", UNSET)
        srv6: PathcompSRv6SID | Unset
        if isinstance(_srv6,  Unset):
            srv6 = UNSET
        else:
            srv6 = PathcompSRv6SID.from_dict(_srv6)




        to_hop = d.pop("to-hop", UNSET)

        pathcomp_segment = cls(
            position=position,
            type_=type_,
            algorithm=algorithm,
            domain=domain,
            epe=epe,
            from_hop=from_hop,
            input_=input_,
            interpretation=interpretation,
            link_key=link_key,
            local_to_headend=local_to_headend,
            name=name,
            node_key=node_key,
            processed_at=processed_at,
            sr_mpls=sr_mpls,
            srv6=srv6,
            to_hop=to_hop,
        )


        pathcomp_segment.additional_properties = d
        return pathcomp_segment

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
