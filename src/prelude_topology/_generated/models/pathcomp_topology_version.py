from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_domain_version import PathcompDomainVersion





T = TypeVar("T", bound="PathcompTopologyVersion")



@_attrs_define
class PathcompTopologyVersion:
    """ 
        Attributes:
            domain (str):
            version (int):
            domains (list[PathcompDomainVersion] | Unset):
     """

    domain: str
    version: int
    domains: list[PathcompDomainVersion] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_domain_version import PathcompDomainVersion # noqa: PLC0415
        domain = self.domain

        version = self.version

        domains: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.domains, Unset):
            domains = []
            for domains_item_data in self.domains:
                domains_item = domains_item_data.to_dict()
                domains.append(domains_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "version": version,
        })
        if domains is not UNSET:
            field_dict["domains"] = domains

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_domain_version import PathcompDomainVersion # noqa: PLC0415
        d = dict(src_dict)
        domain = d.pop("domain")

        version = d.pop("version")

        _domains = d.pop("domains", UNSET)
        domains: list[PathcompDomainVersion] | Unset = UNSET
        if _domains is not UNSET:
            domains = []
            for domains_item_data in _domains:
                domains_item = PathcompDomainVersion.from_dict(domains_item_data)



                domains.append(domains_item)


        pathcomp_topology_version = cls(
            domain=domain,
            version=version,
            domains=domains,
        )


        pathcomp_topology_version.additional_properties = d
        return pathcomp_topology_version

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
