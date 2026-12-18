from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TopologyASLA")



@_attrs_define
class TopologyASLA:
    """ 
        Attributes:
            f_flag (bool):
            r_flag (bool): RSVPTE, SRPolicy, LFA and FlexAlgo are the R, S, F and X bits of SABM.
            s_flag (bool):
            sabm (str): SABM and UDABM are the raw standard and user-defined application bit
                masks; both empty means every application (RFC 9294 2(E)).
            udabm (str):
            x_flag (bool):
            admin_group (int | Unset):
            average_delay (int | Unset):
            bandwidth (float | Unset): Bandwidths in kbps, like GraphLink.Bandwidth (RFC 9294 2(F)/(G) does
                not allow them in an ASLA; kept when received).
            delay_variation (int | Unset):
            extended_admin_group (list[int] | Unset):
            l_flag (bool | Unset): LegacyAttributes is the IS-IS L-flag (RFC 8919): the legacy attributes
                apply to these applications. BGP-LS does not carry it (question
                Q-G0-1): it stays absent for BGP-LS data.
            max_delay (int | Unset):
            min_delay (int | Unset): Unidirectional delays (RFC 8570), microseconds.
            reservable_bandwidth (float | Unset):
            srlgs (list[int] | Unset):
            te_metric (int | Unset):
            unreserved_bandwidth (list[float] | Unset):
     """

    f_flag: bool
    r_flag: bool
    s_flag: bool
    sabm: str
    udabm: str
    x_flag: bool
    admin_group: int | Unset = UNSET
    average_delay: int | Unset = UNSET
    bandwidth: float | Unset = UNSET
    delay_variation: int | Unset = UNSET
    extended_admin_group: list[int] | Unset = UNSET
    l_flag: bool | Unset = UNSET
    max_delay: int | Unset = UNSET
    min_delay: int | Unset = UNSET
    reservable_bandwidth: float | Unset = UNSET
    srlgs: list[int] | Unset = UNSET
    te_metric: int | Unset = UNSET
    unreserved_bandwidth: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        f_flag = self.f_flag

        r_flag = self.r_flag

        s_flag = self.s_flag

        sabm = self.sabm

        udabm = self.udabm

        x_flag = self.x_flag

        admin_group = self.admin_group

        average_delay = self.average_delay

        bandwidth = self.bandwidth

        delay_variation = self.delay_variation

        extended_admin_group: list[int] | Unset = UNSET
        if not isinstance(self.extended_admin_group, Unset):
            extended_admin_group = self.extended_admin_group



        l_flag = self.l_flag

        max_delay = self.max_delay

        min_delay = self.min_delay

        reservable_bandwidth = self.reservable_bandwidth

        srlgs: list[int] | Unset = UNSET
        if not isinstance(self.srlgs, Unset):
            srlgs = self.srlgs



        te_metric = self.te_metric

        unreserved_bandwidth: list[float] | Unset = UNSET
        if not isinstance(self.unreserved_bandwidth, Unset):
            unreserved_bandwidth = self.unreserved_bandwidth




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "f-flag": f_flag,
            "r-flag": r_flag,
            "s-flag": s_flag,
            "sabm": sabm,
            "udabm": udabm,
            "x-flag": x_flag,
        })
        if admin_group is not UNSET:
            field_dict["admin-group"] = admin_group
        if average_delay is not UNSET:
            field_dict["average-delay"] = average_delay
        if bandwidth is not UNSET:
            field_dict["bandwidth"] = bandwidth
        if delay_variation is not UNSET:
            field_dict["delay-variation"] = delay_variation
        if extended_admin_group is not UNSET:
            field_dict["extended-admin-group"] = extended_admin_group
        if l_flag is not UNSET:
            field_dict["l-flag"] = l_flag
        if max_delay is not UNSET:
            field_dict["max-delay"] = max_delay
        if min_delay is not UNSET:
            field_dict["min-delay"] = min_delay
        if reservable_bandwidth is not UNSET:
            field_dict["reservable-bandwidth"] = reservable_bandwidth
        if srlgs is not UNSET:
            field_dict["srlgs"] = srlgs
        if te_metric is not UNSET:
            field_dict["te-metric"] = te_metric
        if unreserved_bandwidth is not UNSET:
            field_dict["unreserved-bandwidth"] = unreserved_bandwidth

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        f_flag = d.pop("f-flag")

        r_flag = d.pop("r-flag")

        s_flag = d.pop("s-flag")

        sabm = d.pop("sabm")

        udabm = d.pop("udabm")

        x_flag = d.pop("x-flag")

        admin_group = d.pop("admin-group", UNSET)

        average_delay = d.pop("average-delay", UNSET)

        bandwidth = d.pop("bandwidth", UNSET)

        delay_variation = d.pop("delay-variation", UNSET)

        extended_admin_group = cast(list[int], d.pop("extended-admin-group", UNSET))


        l_flag = d.pop("l-flag", UNSET)

        max_delay = d.pop("max-delay", UNSET)

        min_delay = d.pop("min-delay", UNSET)

        reservable_bandwidth = d.pop("reservable-bandwidth", UNSET)

        srlgs = cast(list[int], d.pop("srlgs", UNSET))


        te_metric = d.pop("te-metric", UNSET)

        unreserved_bandwidth = cast(list[float], d.pop("unreserved-bandwidth", UNSET))


        topology_asla = cls(
            f_flag=f_flag,
            r_flag=r_flag,
            s_flag=s_flag,
            sabm=sabm,
            udabm=udabm,
            x_flag=x_flag,
            admin_group=admin_group,
            average_delay=average_delay,
            bandwidth=bandwidth,
            delay_variation=delay_variation,
            extended_admin_group=extended_admin_group,
            l_flag=l_flag,
            max_delay=max_delay,
            min_delay=min_delay,
            reservable_bandwidth=reservable_bandwidth,
            srlgs=srlgs,
            te_metric=te_metric,
            unreserved_bandwidth=unreserved_bandwidth,
        )


        topology_asla.additional_properties = d
        return topology_asla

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
