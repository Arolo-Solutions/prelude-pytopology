from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_scope import PathcompScope





T = TypeVar("T", bound="PathcompFAD")



@_attrs_define
class PathcompFAD:
    """ 
        Attributes:
            m_flag (bool):
            metric_type (int):
            priority (int):
            scope (PathcompScope):
            advertised_by (str | Unset):
            calc_type (int | Unset):
            exclude_any (list[int] | Unset):
            exclude_max_delay (int | Unset):
            exclude_min_bandwidth (float | Unset):
            exclude_srlg (list[int] | Unset): ExcludeSRLG, ExcludeMinBandwidth (kbps) and ExcludeMaxDelay (µs) are
                the other link rules of the FAD (4.3 point 4, RFC 9843).
            include_all (list[int] | Unset):
            include_any (list[int] | Unset):
     """

    m_flag: bool
    metric_type: int
    priority: int
    scope: PathcompScope
    advertised_by: str | Unset = UNSET
    calc_type: int | Unset = UNSET
    exclude_any: list[int] | Unset = UNSET
    exclude_max_delay: int | Unset = UNSET
    exclude_min_bandwidth: float | Unset = UNSET
    exclude_srlg: list[int] | Unset = UNSET
    include_all: list[int] | Unset = UNSET
    include_any: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_scope import PathcompScope # noqa: PLC0415
        m_flag = self.m_flag

        metric_type = self.metric_type

        priority = self.priority

        scope = self.scope.to_dict()

        advertised_by = self.advertised_by

        calc_type = self.calc_type

        exclude_any: list[int] | Unset = UNSET
        if not isinstance(self.exclude_any, Unset):
            exclude_any = self.exclude_any



        exclude_max_delay = self.exclude_max_delay

        exclude_min_bandwidth = self.exclude_min_bandwidth

        exclude_srlg: list[int] | Unset = UNSET
        if not isinstance(self.exclude_srlg, Unset):
            exclude_srlg = self.exclude_srlg



        include_all: list[int] | Unset = UNSET
        if not isinstance(self.include_all, Unset):
            include_all = self.include_all



        include_any: list[int] | Unset = UNSET
        if not isinstance(self.include_any, Unset):
            include_any = self.include_any




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "m-flag": m_flag,
            "metric-type": metric_type,
            "priority": priority,
            "scope": scope,
        })
        if advertised_by is not UNSET:
            field_dict["advertised-by"] = advertised_by
        if calc_type is not UNSET:
            field_dict["calc-type"] = calc_type
        if exclude_any is not UNSET:
            field_dict["exclude-any"] = exclude_any
        if exclude_max_delay is not UNSET:
            field_dict["exclude-max-delay"] = exclude_max_delay
        if exclude_min_bandwidth is not UNSET:
            field_dict["exclude-min-bandwidth"] = exclude_min_bandwidth
        if exclude_srlg is not UNSET:
            field_dict["exclude-srlg"] = exclude_srlg
        if include_all is not UNSET:
            field_dict["include-all"] = include_all
        if include_any is not UNSET:
            field_dict["include-any"] = include_any

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_scope import PathcompScope # noqa: PLC0415
        d = dict(src_dict)
        m_flag = d.pop("m-flag")

        metric_type = d.pop("metric-type")

        priority = d.pop("priority")

        scope = PathcompScope.from_dict(d.pop("scope"))




        advertised_by = d.pop("advertised-by", UNSET)

        calc_type = d.pop("calc-type", UNSET)

        exclude_any = cast(list[int], d.pop("exclude-any", UNSET))


        exclude_max_delay = d.pop("exclude-max-delay", UNSET)

        exclude_min_bandwidth = d.pop("exclude-min-bandwidth", UNSET)

        exclude_srlg = cast(list[int], d.pop("exclude-srlg", UNSET))


        include_all = cast(list[int], d.pop("include-all", UNSET))


        include_any = cast(list[int], d.pop("include-any", UNSET))


        pathcomp_fad = cls(
            m_flag=m_flag,
            metric_type=metric_type,
            priority=priority,
            scope=scope,
            advertised_by=advertised_by,
            calc_type=calc_type,
            exclude_any=exclude_any,
            exclude_max_delay=exclude_max_delay,
            exclude_min_bandwidth=exclude_min_bandwidth,
            exclude_srlg=exclude_srlg,
            include_all=include_all,
            include_any=include_any,
        )


        pathcomp_fad.additional_properties = d
        return pathcomp_fad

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
