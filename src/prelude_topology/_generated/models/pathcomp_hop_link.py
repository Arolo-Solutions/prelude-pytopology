from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_metrics import PathcompMetrics





T = TypeVar("T", bound="PathcompHopLink")



@_attrs_define
class PathcompHopLink:
    """ 
        Attributes:
            link_key (str):
            domain (str | Unset):
            kind (str | Unset):
            local_address (str | Unset):
            local_asn (int | Unset):
            metric (PathcompMetrics | Unset):
            remote_address (str | Unset):
            remote_asn (int | Unset):
            scope (str | Unset):
     """

    link_key: str
    domain: str | Unset = UNSET
    kind: str | Unset = UNSET
    local_address: str | Unset = UNSET
    local_asn: int | Unset = UNSET
    metric: PathcompMetrics | Unset = UNSET
    remote_address: str | Unset = UNSET
    remote_asn: int | Unset = UNSET
    scope: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_metrics import PathcompMetrics # noqa: PLC0415
        link_key = self.link_key

        domain = self.domain

        kind = self.kind

        local_address = self.local_address

        local_asn = self.local_asn

        metric: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.to_dict()

        remote_address = self.remote_address

        remote_asn = self.remote_asn

        scope = self.scope


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "link-key": link_key,
        })
        if domain is not UNSET:
            field_dict["domain"] = domain
        if kind is not UNSET:
            field_dict["kind"] = kind
        if local_address is not UNSET:
            field_dict["local-address"] = local_address
        if local_asn is not UNSET:
            field_dict["local-asn"] = local_asn
        if metric is not UNSET:
            field_dict["metric"] = metric
        if remote_address is not UNSET:
            field_dict["remote-address"] = remote_address
        if remote_asn is not UNSET:
            field_dict["remote-asn"] = remote_asn
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_metrics import PathcompMetrics # noqa: PLC0415
        d = dict(src_dict)
        link_key = d.pop("link-key")

        domain = d.pop("domain", UNSET)

        kind = d.pop("kind", UNSET)

        local_address = d.pop("local-address", UNSET)

        local_asn = d.pop("local-asn", UNSET)

        _metric = d.pop("metric", UNSET)
        metric: PathcompMetrics | Unset
        if isinstance(_metric,  Unset):
            metric = UNSET
        else:
            metric = PathcompMetrics.from_dict(_metric)




        remote_address = d.pop("remote-address", UNSET)

        remote_asn = d.pop("remote-asn", UNSET)

        scope = d.pop("scope", UNSET)

        pathcomp_hop_link = cls(
            link_key=link_key,
            domain=domain,
            kind=kind,
            local_address=local_address,
            local_asn=local_asn,
            metric=metric,
            remote_address=remote_address,
            remote_asn=remote_asn,
            scope=scope,
        )


        pathcomp_hop_link.additional_properties = d
        return pathcomp_hop_link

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
