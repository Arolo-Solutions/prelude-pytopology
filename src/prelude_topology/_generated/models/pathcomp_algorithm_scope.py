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





T = TypeVar("T", bound="PathcompAlgorithmScope")



@_attrs_define
class PathcompAlgorithmScope:
    """ 
        Attributes:
            scope (str):
            usable (bool):
            fad (PathcompFAD | Unset):
            metric (PathcompMetric | Unset):
            reason (str | Unset): Reason says why the scope has no topology for the algorithm: no-fad,
                unsupported-calc-type, unsupported-metric-type, unknown-flags,
                unsupported-sub-tlvs.
     """

    scope: str
    usable: bool
    fad: PathcompFAD | Unset = UNSET
    metric: PathcompMetric | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_fad import PathcompFAD # noqa: PLC0415
        scope = self.scope

        usable = self.usable

        fad: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fad, Unset):
            fad = self.fad.to_dict()

        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.value


        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "scope": scope,
            "usable": usable,
        })
        if fad is not UNSET:
            field_dict["fad"] = fad
        if metric is not UNSET:
            field_dict["metric"] = metric
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_fad import PathcompFAD # noqa: PLC0415
        d = dict(src_dict)
        scope = d.pop("scope")

        usable = d.pop("usable")

        _fad = d.pop("fad", UNSET)
        fad: PathcompFAD | Unset
        if isinstance(_fad,  Unset):
            fad = UNSET
        else:
            fad = PathcompFAD.from_dict(_fad)




        _metric = d.pop("metric", UNSET)
        metric: PathcompMetric | Unset
        if isinstance(_metric,  Unset):
            metric = UNSET
        else:
            metric = PathcompMetric(_metric)




        reason = d.pop("reason", UNSET)

        pathcomp_algorithm_scope = cls(
            scope=scope,
            usable=usable,
            fad=fad,
            metric=metric,
            reason=reason,
        )


        pathcomp_algorithm_scope.additional_properties = d
        return pathcomp_algorithm_scope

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
