from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_address_family import PathcompAddressFamily
from ..models.pathcomp_computation import PathcompComputation
from ..models.pathcomp_dataplane import PathcompDataplane
from ..models.pathcomp_metric import PathcompMetric
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_constraints import PathcompConstraints
  from ..models.pathcomp_endpoint import PathcompEndpoint
  from ..models.pathcomp_options import PathcompOptions
  from ..models.pathcomp_request_parameters import PathcompRequestParameters
  from ..models.pathcomp_segment_entry import PathcompSegmentEntry
  from ..models.pathcomp_waypoint import PathcompWaypoint





T = TypeVar("T", bound="PathcompRequest")



@_attrs_define
class PathcompRequest:
    """ 
        Attributes:
            address_family (PathcompAddressFamily | Unset):
            algorithm (int | Unset):
            carriers (list[str] | Unset):
            computation (PathcompComputation | Unset):
            constraints (PathcompConstraints | Unset):
            custom_algorithm (str | Unset):
            dataplane (PathcompDataplane | Unset):
            destination (PathcompEndpoint | Unset):
            domain (str | Unset):
            metric (PathcompMetric | Unset):
            options (PathcompOptions | Unset):
            parameters (PathcompRequestParameters | Unset):
            segment_list (list[PathcompSegmentEntry] | Unset):
            source (PathcompEndpoint | Unset):
            waypoints (list[PathcompWaypoint] | Unset):
     """

    address_family: PathcompAddressFamily | Unset = UNSET
    algorithm: int | Unset = UNSET
    carriers: list[str] | Unset = UNSET
    computation: PathcompComputation | Unset = UNSET
    constraints: PathcompConstraints | Unset = UNSET
    custom_algorithm: str | Unset = UNSET
    dataplane: PathcompDataplane | Unset = UNSET
    destination: PathcompEndpoint | Unset = UNSET
    domain: str | Unset = UNSET
    metric: PathcompMetric | Unset = UNSET
    options: PathcompOptions | Unset = UNSET
    parameters: PathcompRequestParameters | Unset = UNSET
    segment_list: list[PathcompSegmentEntry] | Unset = UNSET
    source: PathcompEndpoint | Unset = UNSET
    waypoints: list[PathcompWaypoint] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_constraints import PathcompConstraints # noqa: PLC0415
        from ..models.pathcomp_endpoint import PathcompEndpoint # noqa: PLC0415
        from ..models.pathcomp_options import PathcompOptions # noqa: PLC0415
        from ..models.pathcomp_request_parameters import PathcompRequestParameters # noqa: PLC0415
        from ..models.pathcomp_segment_entry import PathcompSegmentEntry # noqa: PLC0415
        from ..models.pathcomp_waypoint import PathcompWaypoint # noqa: PLC0415
        address_family: str | Unset = UNSET
        if not isinstance(self.address_family, Unset):
            address_family = self.address_family.value


        algorithm = self.algorithm

        carriers: list[str] | Unset = UNSET
        if not isinstance(self.carriers, Unset):
            carriers = self.carriers



        computation: str | Unset = UNSET
        if not isinstance(self.computation, Unset):
            computation = self.computation.value


        constraints: dict[str, Any] | Unset = UNSET
        if not isinstance(self.constraints, Unset):
            constraints = self.constraints.to_dict()

        custom_algorithm = self.custom_algorithm

        dataplane: str | Unset = UNSET
        if not isinstance(self.dataplane, Unset):
            dataplane = self.dataplane.value


        destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination, Unset):
            destination = self.destination.to_dict()

        domain = self.domain

        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.value


        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        segment_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.segment_list, Unset):
            segment_list = []
            for segment_list_item_data in self.segment_list:
                segment_list_item = segment_list_item_data.to_dict()
                segment_list.append(segment_list_item)



        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        waypoints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.waypoints, Unset):
            waypoints = []
            for waypoints_item_data in self.waypoints:
                waypoints_item = waypoints_item_data.to_dict()
                waypoints.append(waypoints_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if address_family is not UNSET:
            field_dict["address-family"] = address_family
        if algorithm is not UNSET:
            field_dict["algorithm"] = algorithm
        if carriers is not UNSET:
            field_dict["carriers"] = carriers
        if computation is not UNSET:
            field_dict["computation"] = computation
        if constraints is not UNSET:
            field_dict["constraints"] = constraints
        if custom_algorithm is not UNSET:
            field_dict["custom-algorithm"] = custom_algorithm
        if dataplane is not UNSET:
            field_dict["dataplane"] = dataplane
        if destination is not UNSET:
            field_dict["destination"] = destination
        if domain is not UNSET:
            field_dict["domain"] = domain
        if metric is not UNSET:
            field_dict["metric"] = metric
        if options is not UNSET:
            field_dict["options"] = options
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if segment_list is not UNSET:
            field_dict["segment-list"] = segment_list
        if source is not UNSET:
            field_dict["source"] = source
        if waypoints is not UNSET:
            field_dict["waypoints"] = waypoints

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_constraints import PathcompConstraints # noqa: PLC0415
        from ..models.pathcomp_endpoint import PathcompEndpoint # noqa: PLC0415
        from ..models.pathcomp_options import PathcompOptions # noqa: PLC0415
        from ..models.pathcomp_request_parameters import PathcompRequestParameters # noqa: PLC0415
        from ..models.pathcomp_segment_entry import PathcompSegmentEntry # noqa: PLC0415
        from ..models.pathcomp_waypoint import PathcompWaypoint # noqa: PLC0415
        d = dict(src_dict)
        _address_family = d.pop("address-family", UNSET)
        address_family: PathcompAddressFamily | Unset
        if isinstance(_address_family,  Unset):
            address_family = UNSET
        else:
            address_family = PathcompAddressFamily(_address_family)




        algorithm = d.pop("algorithm", UNSET)

        carriers = cast(list[str], d.pop("carriers", UNSET))


        _computation = d.pop("computation", UNSET)
        computation: PathcompComputation | Unset
        if isinstance(_computation,  Unset):
            computation = UNSET
        else:
            computation = PathcompComputation(_computation)




        _constraints = d.pop("constraints", UNSET)
        constraints: PathcompConstraints | Unset
        if isinstance(_constraints,  Unset):
            constraints = UNSET
        else:
            constraints = PathcompConstraints.from_dict(_constraints)




        custom_algorithm = d.pop("custom-algorithm", UNSET)

        _dataplane = d.pop("dataplane", UNSET)
        dataplane: PathcompDataplane | Unset
        if isinstance(_dataplane,  Unset):
            dataplane = UNSET
        else:
            dataplane = PathcompDataplane(_dataplane)




        _destination = d.pop("destination", UNSET)
        destination: PathcompEndpoint | Unset
        if isinstance(_destination,  Unset):
            destination = UNSET
        else:
            destination = PathcompEndpoint.from_dict(_destination)




        domain = d.pop("domain", UNSET)

        _metric = d.pop("metric", UNSET)
        metric: PathcompMetric | Unset
        if isinstance(_metric,  Unset):
            metric = UNSET
        else:
            metric = PathcompMetric(_metric)




        _options = d.pop("options", UNSET)
        options: PathcompOptions | Unset
        if isinstance(_options,  Unset):
            options = UNSET
        else:
            options = PathcompOptions.from_dict(_options)




        _parameters = d.pop("parameters", UNSET)
        parameters: PathcompRequestParameters | Unset
        if isinstance(_parameters,  Unset):
            parameters = UNSET
        else:
            parameters = PathcompRequestParameters.from_dict(_parameters)




        _segment_list = d.pop("segment-list", UNSET)
        segment_list: list[PathcompSegmentEntry] | Unset = UNSET
        if _segment_list is not UNSET:
            segment_list = []
            for segment_list_item_data in _segment_list:
                segment_list_item = PathcompSegmentEntry.from_dict(segment_list_item_data)



                segment_list.append(segment_list_item)


        _source = d.pop("source", UNSET)
        source: PathcompEndpoint | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = PathcompEndpoint.from_dict(_source)




        _waypoints = d.pop("waypoints", UNSET)
        waypoints: list[PathcompWaypoint] | Unset = UNSET
        if _waypoints is not UNSET:
            waypoints = []
            for waypoints_item_data in _waypoints:
                waypoints_item = PathcompWaypoint.from_dict(waypoints_item_data)



                waypoints.append(waypoints_item)


        pathcomp_request = cls(
            address_family=address_family,
            algorithm=algorithm,
            carriers=carriers,
            computation=computation,
            constraints=constraints,
            custom_algorithm=custom_algorithm,
            dataplane=dataplane,
            destination=destination,
            domain=domain,
            metric=metric,
            options=options,
            parameters=parameters,
            segment_list=segment_list,
            source=source,
            waypoints=waypoints,
        )


        pathcomp_request.additional_properties = d
        return pathcomp_request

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
