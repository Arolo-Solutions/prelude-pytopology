from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pathcomp_computation import PathcompComputation
from ..models.pathcomp_dataplane import PathcompDataplane
from ..models.pathcomp_metric import PathcompMetric
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pathcomp_algorithm_info import PathcompAlgorithmInfo
  from ..models.pathcomp_constraint_report import PathcompConstraintReport
  from ..models.pathcomp_cost import PathcompCost
  from ..models.pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun
  from ..models.pathcomp_depth import PathcompDepth
  from ..models.pathcomp_ecmp import PathcompECMP
  from ..models.pathcomp_encoding import PathcompEncoding
  from ..models.pathcomp_log_entry import PathcompLogEntry
  from ..models.pathcomp_node_ref import PathcompNodeRef
  from ..models.pathcomp_path import PathcompPath
  from ..models.pathcomp_response_details import PathcompResponseDetails
  from ..models.pathcomp_segment import PathcompSegment
  from ..models.pathcomp_topology_version import PathcompTopologyVersion
  from ..models.pathcomp_usid_encoding import PathcompUSIDEncoding
  from ..models.pathcomp_warning import PathcompWarning
  from ..models.pathcomp_waypoint_report import PathcompWaypointReport





T = TypeVar("T", bound="PathcompResponse")



@_attrs_define
class PathcompResponse:
    """ 
        Attributes:
            computation (PathcompComputation):
            computed_at (str):
            dataplane (PathcompDataplane):
            duration_us (int):
            status (str):
            warnings (list[PathcompWarning]):
            algorithm (PathcompAlgorithmInfo | Unset):
            atomic_path (PathcompPath | Unset):
            constraints (PathcompConstraintReport | Unset):
            cost (PathcompCost | Unset):
            custom_algorithm (PathcompCustomAlgorithmRun | Unset):
            depth (PathcompDepth | Unset):
            destination (PathcompNodeRef | Unset):
            details (PathcompResponseDetails | Unset):
            ecmp (PathcompECMP | Unset):
            encoding (PathcompEncoding | Unset):
            end (list[PathcompNodeRef] | Unset):
            logs (list[PathcompLogEntry] | Unset):
            metric (PathcompMetric | Unset):
            paths (list[PathcompPath] | Unset):
            scopes_crossed (list[str] | Unset):
            segment_list (list[PathcompSegment] | Unset):
            source (PathcompNodeRef | Unset):
            topology (PathcompTopologyVersion | Unset):
            usid (PathcompUSIDEncoding | Unset):
            waypoints (list[PathcompWaypointReport] | Unset):
     """

    computation: PathcompComputation
    computed_at: str
    dataplane: PathcompDataplane
    duration_us: int
    status: str
    warnings: list[PathcompWarning]
    algorithm: PathcompAlgorithmInfo | Unset = UNSET
    atomic_path: PathcompPath | Unset = UNSET
    constraints: PathcompConstraintReport | Unset = UNSET
    cost: PathcompCost | Unset = UNSET
    custom_algorithm: PathcompCustomAlgorithmRun | Unset = UNSET
    depth: PathcompDepth | Unset = UNSET
    destination: PathcompNodeRef | Unset = UNSET
    details: PathcompResponseDetails | Unset = UNSET
    ecmp: PathcompECMP | Unset = UNSET
    encoding: PathcompEncoding | Unset = UNSET
    end: list[PathcompNodeRef] | Unset = UNSET
    logs: list[PathcompLogEntry] | Unset = UNSET
    metric: PathcompMetric | Unset = UNSET
    paths: list[PathcompPath] | Unset = UNSET
    scopes_crossed: list[str] | Unset = UNSET
    segment_list: list[PathcompSegment] | Unset = UNSET
    source: PathcompNodeRef | Unset = UNSET
    topology: PathcompTopologyVersion | Unset = UNSET
    usid: PathcompUSIDEncoding | Unset = UNSET
    waypoints: list[PathcompWaypointReport] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pathcomp_algorithm_info import PathcompAlgorithmInfo # noqa: PLC0415
        from ..models.pathcomp_constraint_report import PathcompConstraintReport # noqa: PLC0415
        from ..models.pathcomp_cost import PathcompCost # noqa: PLC0415
        from ..models.pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun # noqa: PLC0415
        from ..models.pathcomp_depth import PathcompDepth # noqa: PLC0415
        from ..models.pathcomp_ecmp import PathcompECMP # noqa: PLC0415
        from ..models.pathcomp_encoding import PathcompEncoding # noqa: PLC0415
        from ..models.pathcomp_log_entry import PathcompLogEntry # noqa: PLC0415
        from ..models.pathcomp_node_ref import PathcompNodeRef # noqa: PLC0415
        from ..models.pathcomp_path import PathcompPath # noqa: PLC0415
        from ..models.pathcomp_response_details import PathcompResponseDetails # noqa: PLC0415
        from ..models.pathcomp_segment import PathcompSegment # noqa: PLC0415
        from ..models.pathcomp_topology_version import PathcompTopologyVersion # noqa: PLC0415
        from ..models.pathcomp_usid_encoding import PathcompUSIDEncoding # noqa: PLC0415
        from ..models.pathcomp_warning import PathcompWarning # noqa: PLC0415
        from ..models.pathcomp_waypoint_report import PathcompWaypointReport # noqa: PLC0415
        computation = self.computation.value

        computed_at = self.computed_at

        dataplane = self.dataplane.value

        duration_us = self.duration_us

        status = self.status

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.to_dict()
            warnings.append(warnings_item)



        algorithm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.algorithm, Unset):
            algorithm = self.algorithm.to_dict()

        atomic_path: dict[str, Any] | Unset = UNSET
        if not isinstance(self.atomic_path, Unset):
            atomic_path = self.atomic_path.to_dict()

        constraints: dict[str, Any] | Unset = UNSET
        if not isinstance(self.constraints, Unset):
            constraints = self.constraints.to_dict()

        cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost, Unset):
            cost = self.cost.to_dict()

        custom_algorithm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_algorithm, Unset):
            custom_algorithm = self.custom_algorithm.to_dict()

        depth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.depth, Unset):
            depth = self.depth.to_dict()

        destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination, Unset):
            destination = self.destination.to_dict()

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        ecmp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ecmp, Unset):
            ecmp = self.ecmp.to_dict()

        encoding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encoding, Unset):
            encoding = self.encoding.to_dict()

        end: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = []
            for end_item_data in self.end:
                end_item = end_item_data.to_dict()
                end.append(end_item)



        logs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.logs, Unset):
            logs = []
            for logs_item_data in self.logs:
                logs_item = logs_item_data.to_dict()
                logs.append(logs_item)



        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.value


        paths: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.paths, Unset):
            paths = []
            for paths_item_data in self.paths:
                paths_item = paths_item_data.to_dict()
                paths.append(paths_item)



        scopes_crossed: list[str] | Unset = UNSET
        if not isinstance(self.scopes_crossed, Unset):
            scopes_crossed = self.scopes_crossed



        segment_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.segment_list, Unset):
            segment_list = []
            for segment_list_item_data in self.segment_list:
                segment_list_item = segment_list_item_data.to_dict()
                segment_list.append(segment_list_item)



        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        topology: dict[str, Any] | Unset = UNSET
        if not isinstance(self.topology, Unset):
            topology = self.topology.to_dict()

        usid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usid, Unset):
            usid = self.usid.to_dict()

        waypoints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.waypoints, Unset):
            waypoints = []
            for waypoints_item_data in self.waypoints:
                waypoints_item = waypoints_item_data.to_dict()
                waypoints.append(waypoints_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "computation": computation,
            "computed-at": computed_at,
            "dataplane": dataplane,
            "duration-us": duration_us,
            "status": status,
            "warnings": warnings,
        })
        if algorithm is not UNSET:
            field_dict["algorithm"] = algorithm
        if atomic_path is not UNSET:
            field_dict["atomic-path"] = atomic_path
        if constraints is not UNSET:
            field_dict["constraints"] = constraints
        if cost is not UNSET:
            field_dict["cost"] = cost
        if custom_algorithm is not UNSET:
            field_dict["custom-algorithm"] = custom_algorithm
        if depth is not UNSET:
            field_dict["depth"] = depth
        if destination is not UNSET:
            field_dict["destination"] = destination
        if details is not UNSET:
            field_dict["details"] = details
        if ecmp is not UNSET:
            field_dict["ecmp"] = ecmp
        if encoding is not UNSET:
            field_dict["encoding"] = encoding
        if end is not UNSET:
            field_dict["end"] = end
        if logs is not UNSET:
            field_dict["logs"] = logs
        if metric is not UNSET:
            field_dict["metric"] = metric
        if paths is not UNSET:
            field_dict["paths"] = paths
        if scopes_crossed is not UNSET:
            field_dict["scopes-crossed"] = scopes_crossed
        if segment_list is not UNSET:
            field_dict["segment-list"] = segment_list
        if source is not UNSET:
            field_dict["source"] = source
        if topology is not UNSET:
            field_dict["topology"] = topology
        if usid is not UNSET:
            field_dict["usid"] = usid
        if waypoints is not UNSET:
            field_dict["waypoints"] = waypoints

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pathcomp_algorithm_info import PathcompAlgorithmInfo # noqa: PLC0415
        from ..models.pathcomp_constraint_report import PathcompConstraintReport # noqa: PLC0415
        from ..models.pathcomp_cost import PathcompCost # noqa: PLC0415
        from ..models.pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun # noqa: PLC0415
        from ..models.pathcomp_depth import PathcompDepth # noqa: PLC0415
        from ..models.pathcomp_ecmp import PathcompECMP # noqa: PLC0415
        from ..models.pathcomp_encoding import PathcompEncoding # noqa: PLC0415
        from ..models.pathcomp_log_entry import PathcompLogEntry # noqa: PLC0415
        from ..models.pathcomp_node_ref import PathcompNodeRef # noqa: PLC0415
        from ..models.pathcomp_path import PathcompPath # noqa: PLC0415
        from ..models.pathcomp_response_details import PathcompResponseDetails # noqa: PLC0415
        from ..models.pathcomp_segment import PathcompSegment # noqa: PLC0415
        from ..models.pathcomp_topology_version import PathcompTopologyVersion # noqa: PLC0415
        from ..models.pathcomp_usid_encoding import PathcompUSIDEncoding # noqa: PLC0415
        from ..models.pathcomp_warning import PathcompWarning # noqa: PLC0415
        from ..models.pathcomp_waypoint_report import PathcompWaypointReport # noqa: PLC0415
        d = dict(src_dict)
        computation = PathcompComputation(d.pop("computation"))




        computed_at = d.pop("computed-at")

        dataplane = PathcompDataplane(d.pop("dataplane"))




        duration_us = d.pop("duration-us")

        status = d.pop("status")

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in (_warnings):
            warnings_item = PathcompWarning.from_dict(warnings_item_data)



            warnings.append(warnings_item)


        _algorithm = d.pop("algorithm", UNSET)
        algorithm: PathcompAlgorithmInfo | Unset
        if isinstance(_algorithm,  Unset):
            algorithm = UNSET
        else:
            algorithm = PathcompAlgorithmInfo.from_dict(_algorithm)




        _atomic_path = d.pop("atomic-path", UNSET)
        atomic_path: PathcompPath | Unset
        if isinstance(_atomic_path,  Unset):
            atomic_path = UNSET
        else:
            atomic_path = PathcompPath.from_dict(_atomic_path)




        _constraints = d.pop("constraints", UNSET)
        constraints: PathcompConstraintReport | Unset
        if isinstance(_constraints,  Unset):
            constraints = UNSET
        else:
            constraints = PathcompConstraintReport.from_dict(_constraints)




        _cost = d.pop("cost", UNSET)
        cost: PathcompCost | Unset
        if isinstance(_cost,  Unset):
            cost = UNSET
        else:
            cost = PathcompCost.from_dict(_cost)




        _custom_algorithm = d.pop("custom-algorithm", UNSET)
        custom_algorithm: PathcompCustomAlgorithmRun | Unset
        if isinstance(_custom_algorithm,  Unset):
            custom_algorithm = UNSET
        else:
            custom_algorithm = PathcompCustomAlgorithmRun.from_dict(_custom_algorithm)




        _depth = d.pop("depth", UNSET)
        depth: PathcompDepth | Unset
        if isinstance(_depth,  Unset):
            depth = UNSET
        else:
            depth = PathcompDepth.from_dict(_depth)




        _destination = d.pop("destination", UNSET)
        destination: PathcompNodeRef | Unset
        if isinstance(_destination,  Unset):
            destination = UNSET
        else:
            destination = PathcompNodeRef.from_dict(_destination)




        _details = d.pop("details", UNSET)
        details: PathcompResponseDetails | Unset
        if isinstance(_details,  Unset):
            details = UNSET
        else:
            details = PathcompResponseDetails.from_dict(_details)




        _ecmp = d.pop("ecmp", UNSET)
        ecmp: PathcompECMP | Unset
        if isinstance(_ecmp,  Unset):
            ecmp = UNSET
        else:
            ecmp = PathcompECMP.from_dict(_ecmp)




        _encoding = d.pop("encoding", UNSET)
        encoding: PathcompEncoding | Unset
        if isinstance(_encoding,  Unset):
            encoding = UNSET
        else:
            encoding = PathcompEncoding.from_dict(_encoding)




        _end = d.pop("end", UNSET)
        end: list[PathcompNodeRef] | Unset = UNSET
        if _end is not UNSET:
            end = []
            for end_item_data in _end:
                end_item = PathcompNodeRef.from_dict(end_item_data)



                end.append(end_item)


        _logs = d.pop("logs", UNSET)
        logs: list[PathcompLogEntry] | Unset = UNSET
        if _logs is not UNSET:
            logs = []
            for logs_item_data in _logs:
                logs_item = PathcompLogEntry.from_dict(logs_item_data)



                logs.append(logs_item)


        _metric = d.pop("metric", UNSET)
        metric: PathcompMetric | Unset
        if isinstance(_metric,  Unset):
            metric = UNSET
        else:
            metric = PathcompMetric(_metric)




        _paths = d.pop("paths", UNSET)
        paths: list[PathcompPath] | Unset = UNSET
        if _paths is not UNSET:
            paths = []
            for paths_item_data in _paths:
                paths_item = PathcompPath.from_dict(paths_item_data)



                paths.append(paths_item)


        scopes_crossed = cast(list[str], d.pop("scopes-crossed", UNSET))


        _segment_list = d.pop("segment-list", UNSET)
        segment_list: list[PathcompSegment] | Unset = UNSET
        if _segment_list is not UNSET:
            segment_list = []
            for segment_list_item_data in _segment_list:
                segment_list_item = PathcompSegment.from_dict(segment_list_item_data)



                segment_list.append(segment_list_item)


        _source = d.pop("source", UNSET)
        source: PathcompNodeRef | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = PathcompNodeRef.from_dict(_source)




        _topology = d.pop("topology", UNSET)
        topology: PathcompTopologyVersion | Unset
        if isinstance(_topology,  Unset):
            topology = UNSET
        else:
            topology = PathcompTopologyVersion.from_dict(_topology)




        _usid = d.pop("usid", UNSET)
        usid: PathcompUSIDEncoding | Unset
        if isinstance(_usid,  Unset):
            usid = UNSET
        else:
            usid = PathcompUSIDEncoding.from_dict(_usid)




        _waypoints = d.pop("waypoints", UNSET)
        waypoints: list[PathcompWaypointReport] | Unset = UNSET
        if _waypoints is not UNSET:
            waypoints = []
            for waypoints_item_data in _waypoints:
                waypoints_item = PathcompWaypointReport.from_dict(waypoints_item_data)



                waypoints.append(waypoints_item)


        pathcomp_response = cls(
            computation=computation,
            computed_at=computed_at,
            dataplane=dataplane,
            duration_us=duration_us,
            status=status,
            warnings=warnings,
            algorithm=algorithm,
            atomic_path=atomic_path,
            constraints=constraints,
            cost=cost,
            custom_algorithm=custom_algorithm,
            depth=depth,
            destination=destination,
            details=details,
            ecmp=ecmp,
            encoding=encoding,
            end=end,
            logs=logs,
            metric=metric,
            paths=paths,
            scopes_crossed=scopes_crossed,
            segment_list=segment_list,
            source=source,
            topology=topology,
            usid=usid,
            waypoints=waypoints,
        )


        pathcomp_response.additional_properties = d
        return pathcomp_response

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
