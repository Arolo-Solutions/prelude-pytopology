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
  from ..models.pathcomp_algorithm_coverage import PathcompAlgorithmCoverage
  from ..models.pathcomp_algorithm_inconsistency import PathcompAlgorithmInconsistency
  from ..models.pathcomp_algorithm_scope import PathcompAlgorithmScope





T = TypeVar("T", bound="PathcompAlgorithmSummary")



@_attrs_define
class PathcompAlgorithmSummary:
    """ 
        Attributes:
            id (int):
            inconsistencies (list[PathcompAlgorithmInconsistency] | Unset):
            native_metric (PathcompMetric | Unset):
            scopes (list[PathcompAlgorithmScope] | Unset): Scopes are the scopes of the domain with the winning FAD of a
                Flex-Algo (absent for 0 and 1).
            sr_mpls (PathcompAlgorithmCoverage | Unset):
            srv6 (PathcompAlgorithmCoverage | Unset):
     """

    id: int
    inconsistencies: list[PathcompAlgorithmInconsistency] | Unset = UNSET
    native_metric: PathcompMetric | Unset = UNSET
    scopes: list[PathcompAlgorithmScope] | Unset = UNSET
    sr_mpls: PathcompAlgorithmCoverage | Unset = UNSET
    srv6: PathcompAlgorithmCoverage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_algorithm_coverage import PathcompAlgorithmCoverage # noqa: PLC0415
        from ..models.pathcomp_algorithm_inconsistency import PathcompAlgorithmInconsistency # noqa: PLC0415
        from ..models.pathcomp_algorithm_scope import PathcompAlgorithmScope # noqa: PLC0415
        id = self.id

        inconsistencies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inconsistencies, Unset):
            inconsistencies = []
            for inconsistencies_item_data in self.inconsistencies:
                inconsistencies_item = inconsistencies_item_data.to_dict()
                inconsistencies.append(inconsistencies_item)



        native_metric: str | Unset = UNSET
        if not isinstance(self.native_metric, Unset):
            native_metric = self.native_metric.value


        scopes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item = scopes_item_data.to_dict()
                scopes.append(scopes_item)



        sr_mpls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sr_mpls, Unset):
            sr_mpls = self.sr_mpls.to_dict()

        srv6: dict[str, Any] | Unset = UNSET
        if not isinstance(self.srv6, Unset):
            srv6 = self.srv6.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if inconsistencies is not UNSET:
            field_dict["inconsistencies"] = inconsistencies
        if native_metric is not UNSET:
            field_dict["native-metric"] = native_metric
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if sr_mpls is not UNSET:
            field_dict["sr-mpls"] = sr_mpls
        if srv6 is not UNSET:
            field_dict["srv6"] = srv6

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_algorithm_coverage import PathcompAlgorithmCoverage # noqa: PLC0415
        from ..models.pathcomp_algorithm_inconsistency import PathcompAlgorithmInconsistency # noqa: PLC0415
        from ..models.pathcomp_algorithm_scope import PathcompAlgorithmScope # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        _inconsistencies = d.pop("inconsistencies", UNSET)
        inconsistencies: list[PathcompAlgorithmInconsistency] | Unset = UNSET
        if _inconsistencies is not UNSET:
            inconsistencies = []
            for inconsistencies_item_data in _inconsistencies:
                inconsistencies_item = PathcompAlgorithmInconsistency.from_dict(inconsistencies_item_data)



                inconsistencies.append(inconsistencies_item)


        _native_metric = d.pop("native-metric", UNSET)
        native_metric: PathcompMetric | Unset
        if isinstance(_native_metric,  Unset):
            native_metric = UNSET
        else:
            native_metric = PathcompMetric(_native_metric)




        _scopes = d.pop("scopes", UNSET)
        scopes: list[PathcompAlgorithmScope] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = PathcompAlgorithmScope.from_dict(scopes_item_data)



                scopes.append(scopes_item)


        _sr_mpls = d.pop("sr-mpls", UNSET)
        sr_mpls: PathcompAlgorithmCoverage | Unset
        if isinstance(_sr_mpls,  Unset):
            sr_mpls = UNSET
        else:
            sr_mpls = PathcompAlgorithmCoverage.from_dict(_sr_mpls)




        _srv6 = d.pop("srv6", UNSET)
        srv6: PathcompAlgorithmCoverage | Unset
        if isinstance(_srv6,  Unset):
            srv6 = UNSET
        else:
            srv6 = PathcompAlgorithmCoverage.from_dict(_srv6)




        pathcomp_algorithm_summary = cls(
            id=id,
            inconsistencies=inconsistencies,
            native_metric=native_metric,
            scopes=scopes,
            sr_mpls=sr_mpls,
            srv6=srv6,
        )


        pathcomp_algorithm_summary.additional_properties = d
        return pathcomp_algorithm_summary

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
