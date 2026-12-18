from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_algorithm_summary import PathcompAlgorithmSummary
  from ..models.pathcomp_domain_link_metrics import PathcompDomainLinkMetrics





T = TypeVar("T", bound="PathcompDomainAlgorithms")



@_attrs_define
class PathcompDomainAlgorithms:
    """ 
        Attributes:
            algorithms (list[PathcompAlgorithmSummary]):
            domain (str):
            link_metrics (PathcompDomainLinkMetrics):
            version (int):
     """

    algorithms: list[PathcompAlgorithmSummary]
    domain: str
    link_metrics: PathcompDomainLinkMetrics
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_algorithm_summary import PathcompAlgorithmSummary # noqa: PLC0415
        from ..models.pathcomp_domain_link_metrics import PathcompDomainLinkMetrics # noqa: PLC0415
        algorithms = []
        for algorithms_item_data in self.algorithms:
            algorithms_item = algorithms_item_data.to_dict()
            algorithms.append(algorithms_item)



        domain = self.domain

        link_metrics = self.link_metrics.to_dict()

        version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithms": algorithms,
            "domain": domain,
            "link-metrics": link_metrics,
            "version": version,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_algorithm_summary import PathcompAlgorithmSummary # noqa: PLC0415
        from ..models.pathcomp_domain_link_metrics import PathcompDomainLinkMetrics # noqa: PLC0415
        d = dict(src_dict)
        algorithms = []
        _algorithms = d.pop("algorithms")
        for algorithms_item_data in (_algorithms):
            algorithms_item = PathcompAlgorithmSummary.from_dict(algorithms_item_data)



            algorithms.append(algorithms_item)


        domain = d.pop("domain")

        link_metrics = PathcompDomainLinkMetrics.from_dict(d.pop("link-metrics"))




        version = d.pop("version")

        pathcomp_domain_algorithms = cls(
            algorithms=algorithms,
            domain=domain,
            link_metrics=link_metrics,
            version=version,
        )


        pathcomp_domain_algorithms.additional_properties = d
        return pathcomp_domain_algorithms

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
