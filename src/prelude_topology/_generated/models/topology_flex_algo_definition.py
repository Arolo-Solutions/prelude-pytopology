from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TopologyFlexAlgoDefinition")



@_attrs_define
class TopologyFlexAlgoDefinition:
    """ 
        Attributes:
            algorithm (int):
            calc_type (int):
            calc_type_name (str): Human-readable: "SPF"
            m_flag (bool):
            metric_type (int):
            metric_type_name (str): Human-readable: "IGP", "Delay", "TE"
            priority (int):
            exclude_any (int | Unset):
            exclude_any_bits (list[int] | Unset): Bit positions set in the effective exclude-any group
            exclude_any_extended (list[int] | Unset):
            exclude_max_delay (int | Unset): ExcludeMaxDelay (RFC 9843, sub-TLV 1050) is in microseconds, compared
                with the link min delay; nil when not advertised.
            exclude_min_bandwidth (float | Unset): ExcludeMinBandwidth (RFC 9843, sub-TLV 1049) is in kbps, like
                GraphLink.Bandwidth; nil when not advertised (spec 3.5 P20).
            exclude_srlgs (list[int] | Unset): SRLG values to exclude
            flags (str | Unset): Flags is the FAD flags sub-TLV (1043), every octet; MFlag repeats its
                M-flag (spec 3.5 P18).
            include_all (int | Unset):
            include_all_bits (list[int] | Unset): Bit positions set in the effective include-all group
            include_all_extended (list[int] | Unset):
            include_any (int | Unset):
            include_any_bits (list[int] | Unset): Bit positions set in the effective include-any group
            include_any_extended (list[int] | Unset):
            scope (str | Unset): ScopeLabel is the text form of Scope in an export ("isis-l1:49.0001",
                "ospfv2:0.0.0.0"). It is only filled in exports and read by imports.
            unsupported_sub_tlvs (list[int] | Unset): UnsupportedSubTLVs lists the types of the FAD sub-TLVs present but not
                understood (question G3-4). Any of them makes the FAD unusable.
     """

    algorithm: int
    calc_type: int
    calc_type_name: str
    m_flag: bool
    metric_type: int
    metric_type_name: str
    priority: int
    exclude_any: int | Unset = UNSET
    exclude_any_bits: list[int] | Unset = UNSET
    exclude_any_extended: list[int] | Unset = UNSET
    exclude_max_delay: int | Unset = UNSET
    exclude_min_bandwidth: float | Unset = UNSET
    exclude_srlgs: list[int] | Unset = UNSET
    flags: str | Unset = UNSET
    include_all: int | Unset = UNSET
    include_all_bits: list[int] | Unset = UNSET
    include_all_extended: list[int] | Unset = UNSET
    include_any: int | Unset = UNSET
    include_any_bits: list[int] | Unset = UNSET
    include_any_extended: list[int] | Unset = UNSET
    scope: str | Unset = UNSET
    unsupported_sub_tlvs: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        calc_type = self.calc_type

        calc_type_name = self.calc_type_name

        m_flag = self.m_flag

        metric_type = self.metric_type

        metric_type_name = self.metric_type_name

        priority = self.priority

        exclude_any = self.exclude_any

        exclude_any_bits: list[int] | Unset = UNSET
        if not isinstance(self.exclude_any_bits, Unset):
            exclude_any_bits = self.exclude_any_bits



        exclude_any_extended: list[int] | Unset = UNSET
        if not isinstance(self.exclude_any_extended, Unset):
            exclude_any_extended = self.exclude_any_extended



        exclude_max_delay = self.exclude_max_delay

        exclude_min_bandwidth = self.exclude_min_bandwidth

        exclude_srlgs: list[int] | Unset = UNSET
        if not isinstance(self.exclude_srlgs, Unset):
            exclude_srlgs = self.exclude_srlgs



        flags = self.flags

        include_all = self.include_all

        include_all_bits: list[int] | Unset = UNSET
        if not isinstance(self.include_all_bits, Unset):
            include_all_bits = self.include_all_bits



        include_all_extended: list[int] | Unset = UNSET
        if not isinstance(self.include_all_extended, Unset):
            include_all_extended = self.include_all_extended



        include_any = self.include_any

        include_any_bits: list[int] | Unset = UNSET
        if not isinstance(self.include_any_bits, Unset):
            include_any_bits = self.include_any_bits



        include_any_extended: list[int] | Unset = UNSET
        if not isinstance(self.include_any_extended, Unset):
            include_any_extended = self.include_any_extended



        scope = self.scope

        unsupported_sub_tlvs: list[int] | Unset = UNSET
        if not isinstance(self.unsupported_sub_tlvs, Unset):
            unsupported_sub_tlvs = self.unsupported_sub_tlvs




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "calc-type": calc_type,
            "calc-type-name": calc_type_name,
            "m-flag": m_flag,
            "metric-type": metric_type,
            "metric-type-name": metric_type_name,
            "priority": priority,
        })
        if exclude_any is not UNSET:
            field_dict["exclude-any"] = exclude_any
        if exclude_any_bits is not UNSET:
            field_dict["exclude-any-bits"] = exclude_any_bits
        if exclude_any_extended is not UNSET:
            field_dict["exclude-any-extended"] = exclude_any_extended
        if exclude_max_delay is not UNSET:
            field_dict["exclude-max-delay"] = exclude_max_delay
        if exclude_min_bandwidth is not UNSET:
            field_dict["exclude-min-bandwidth"] = exclude_min_bandwidth
        if exclude_srlgs is not UNSET:
            field_dict["exclude-srlgs"] = exclude_srlgs
        if flags is not UNSET:
            field_dict["flags"] = flags
        if include_all is not UNSET:
            field_dict["include-all"] = include_all
        if include_all_bits is not UNSET:
            field_dict["include-all-bits"] = include_all_bits
        if include_all_extended is not UNSET:
            field_dict["include-all-extended"] = include_all_extended
        if include_any is not UNSET:
            field_dict["include-any"] = include_any
        if include_any_bits is not UNSET:
            field_dict["include-any-bits"] = include_any_bits
        if include_any_extended is not UNSET:
            field_dict["include-any-extended"] = include_any_extended
        if scope is not UNSET:
            field_dict["scope"] = scope
        if unsupported_sub_tlvs is not UNSET:
            field_dict["unsupported-sub-tlvs"] = unsupported_sub_tlvs

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        algorithm = d.pop("algorithm")

        calc_type = d.pop("calc-type")

        calc_type_name = d.pop("calc-type-name")

        m_flag = d.pop("m-flag")

        metric_type = d.pop("metric-type")

        metric_type_name = d.pop("metric-type-name")

        priority = d.pop("priority")

        exclude_any = d.pop("exclude-any", UNSET)

        exclude_any_bits = cast(list[int], d.pop("exclude-any-bits", UNSET))


        exclude_any_extended = cast(list[int], d.pop("exclude-any-extended", UNSET))


        exclude_max_delay = d.pop("exclude-max-delay", UNSET)

        exclude_min_bandwidth = d.pop("exclude-min-bandwidth", UNSET)

        exclude_srlgs = cast(list[int], d.pop("exclude-srlgs", UNSET))


        flags = d.pop("flags", UNSET)

        include_all = d.pop("include-all", UNSET)

        include_all_bits = cast(list[int], d.pop("include-all-bits", UNSET))


        include_all_extended = cast(list[int], d.pop("include-all-extended", UNSET))


        include_any = d.pop("include-any", UNSET)

        include_any_bits = cast(list[int], d.pop("include-any-bits", UNSET))


        include_any_extended = cast(list[int], d.pop("include-any-extended", UNSET))


        scope = d.pop("scope", UNSET)

        unsupported_sub_tlvs = cast(list[int], d.pop("unsupported-sub-tlvs", UNSET))


        topology_flex_algo_definition = cls(
            algorithm=algorithm,
            calc_type=calc_type,
            calc_type_name=calc_type_name,
            m_flag=m_flag,
            metric_type=metric_type,
            metric_type_name=metric_type_name,
            priority=priority,
            exclude_any=exclude_any,
            exclude_any_bits=exclude_any_bits,
            exclude_any_extended=exclude_any_extended,
            exclude_max_delay=exclude_max_delay,
            exclude_min_bandwidth=exclude_min_bandwidth,
            exclude_srlgs=exclude_srlgs,
            flags=flags,
            include_all=include_all,
            include_all_bits=include_all_bits,
            include_all_extended=include_all_extended,
            include_any=include_any,
            include_any_bits=include_any_bits,
            include_any_extended=include_any_extended,
            scope=scope,
            unsupported_sub_tlvs=unsupported_sub_tlvs,
        )


        topology_flex_algo_definition.additional_properties = d
        return topology_flex_algo_definition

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
