""" Contains all the data models used in inputs/outputs """

from .bgp_api_bgp_peer_create_request import BgpApiBGPPeerCreateRequest
from .bgp_api_bgp_peer_update_request import BgpApiBGPPeerUpdateRequest
from .custom_code_error import CustomCodeError
from .custom_field_error import CustomFieldError
from .custom_part_summary import CustomPartSummary
from .custom_summary import CustomSummary
from .history_entry import HistoryEntry
from .history_entry_request import HistoryEntryRequest
from .metrics_web_bgp_check import MetricsWebBGPCheck
from .metrics_web_database_check import MetricsWebDatabaseCheck
from .metrics_web_health_checks import MetricsWebHealthChecks
from .metrics_web_health_response import MetricsWebHealthResponse
from .metrics_web_licensing_check import MetricsWebLicensingCheck
from .metrics_web_outputs_check import MetricsWebOutputsCheck
from .metrics_web_topology_check import MetricsWebTopologyCheck
from .models_bgp_peer import ModelsBGPPeer
from .models_output import ModelsOutput
from .models_path_algorithm_parameter import ModelsPathAlgorithmParameter
from .models_path_algorithm_part import ModelsPathAlgorithmPart
from .output_api_output_create_request import OutputApiOutputCreateRequest
from .output_api_output_update_request import OutputApiOutputUpdateRequest
from .pathcomp_address_family import PathcompAddressFamily
from .pathcomp_adjacency_protection import PathcompAdjacencyProtection
from .pathcomp_algorithm_coverage import PathcompAlgorithmCoverage
from .pathcomp_algorithm_inconsistency import PathcompAlgorithmInconsistency
from .pathcomp_algorithm_info import PathcompAlgorithmInfo
from .pathcomp_algorithm_scope import PathcompAlgorithmScope
from .pathcomp_algorithm_summary import PathcompAlgorithmSummary
from .pathcomp_api_algorithm_answer import PathcompApiAlgorithmAnswer
from .pathcomp_api_call_entry import PathcompApiCallEntry
from .pathcomp_api_call_error import PathcompApiCallError
from .pathcomp_api_call_log import PathcompApiCallLog
from .pathcomp_api_call_request import PathcompApiCallRequest
from .pathcomp_api_call_request_parameters import PathcompApiCallRequestParameters
from .pathcomp_api_call_result import PathcompApiCallResult
from .pathcomp_api_call_time import PathcompApiCallTime
from .pathcomp_api_check_result import PathcompApiCheckResult
from .pathcomp_api_definition_body import PathcompApiDefinitionBody
from .pathcomp_api_definition_details import PathcompApiDefinitionDetails
from .pathcomp_api_definition_problem import PathcompApiDefinitionProblem
from .pathcomp_api_enabled_body import PathcompApiEnabledBody
from .pathcomp_api_history_body import PathcompApiHistoryBody
from .pathcomp_api_history_body_request import PathcompApiHistoryBodyRequest
from .pathcomp_api_part_stats import PathcompApiPartStats
from .pathcomp_api_part_time import PathcompApiPartTime
from .pathcomp_api_problem import PathcompApiProblem
from .pathcomp_api_problem_details import PathcompApiProblemDetails
from .pathcomp_api_run_time import PathcompApiRunTime
from .pathcomp_api_test_run_body import PathcompApiTestRunBody
from .pathcomp_api_test_run_body_request import PathcompApiTestRunBodyRequest
from .pathcomp_api_time_stats import PathcompApiTimeStats
from .pathcomp_border_domain import PathcompBorderDomain
from .pathcomp_carrier import PathcompCarrier
from .pathcomp_code import PathcompCode
from .pathcomp_computation import PathcompComputation
from .pathcomp_constraint_report import PathcompConstraintReport
from .pathcomp_constraints import PathcompConstraints
from .pathcomp_cost import PathcompCost
from .pathcomp_custom_algorithm_run import PathcompCustomAlgorithmRun
from .pathcomp_dataplane import PathcompDataplane
from .pathcomp_depth import PathcompDepth
from .pathcomp_domain_algorithms import PathcompDomainAlgorithms
from .pathcomp_domain_link_metrics import PathcompDomainLinkMetrics
from .pathcomp_domain_version import PathcompDomainVersion
from .pathcomp_ecmp import PathcompECMP
from .pathcomp_encoding import PathcompEncoding
from .pathcomp_endpoint import PathcompEndpoint
from .pathcomp_fad import PathcompFAD
from .pathcomp_hop import PathcompHop
from .pathcomp_hop_link import PathcompHopLink
from .pathcomp_interpretation import PathcompInterpretation
from .pathcomp_label_by_next_hop import PathcompLabelByNextHop
from .pathcomp_link_ref import PathcompLinkRef
from .pathcomp_log_entry import PathcompLogEntry
from .pathcomp_max_cost import PathcompMaxCost
from .pathcomp_metric import PathcompMetric
from .pathcomp_metrics import PathcompMetrics
from .pathcomp_min_bandwidth import PathcompMinBandwidth
from .pathcomp_node_ref import PathcompNodeRef
from .pathcomp_options import PathcompOptions
from .pathcomp_origin import PathcompOrigin
from .pathcomp_part import PathcompPart
from .pathcomp_path import PathcompPath
from .pathcomp_request import PathcompRequest
from .pathcomp_request_parameters import PathcompRequestParameters
from .pathcomp_response import PathcompResponse
from .pathcomp_response_details import PathcompResponseDetails
from .pathcomp_route import PathcompRoute
from .pathcomp_s_rv_6sid import PathcompSRv6SID
from .pathcomp_scope import PathcompScope
from .pathcomp_segment import PathcompSegment
from .pathcomp_segment_entry import PathcompSegmentEntry
from .pathcomp_segment_input import PathcompSegmentInput
from .pathcomp_segment_type import PathcompSegmentType
from .pathcomp_srmplssid import PathcompSRMPLSSID
from .pathcomp_topology_version import PathcompTopologyVersion
from .pathcomp_usid_encoding import PathcompUSIDEncoding
from .pathcomp_usid_ref import PathcompUSIDRef
from .pathcomp_usid_type import PathcompUSIDType
from .pathcomp_warning import PathcompWarning
from .pathcomp_warning_details import PathcompWarningDetails
from .pathcomp_waypoint import PathcompWaypoint
from .pathcomp_waypoint_report import PathcompWaypointReport
from .request_problem_details import RequestProblemDetails
from .request_problem_error import RequestProblemError
from .topology_adj_sid_flags import TopologyAdjSIDFlags
from .topology_api_topology_stats_response import TopologyApiTopologyStatsResponse
from .topology_api_topology_stats_response_stats import TopologyApiTopologyStatsResponseStats
from .topology_asla import TopologyASLA
from .topology_border_domain_export import TopologyBorderDomainExport
from .topology_border_node_export import TopologyBorderNodeExport
from .topology_connected_set_export import TopologyConnectedSetExport
from .topology_domain_version import TopologyDomainVersion
from .topology_epes_rv_6sid_export import TopologyEPESRv6SIDExport
from .topology_epesid import TopologyEPESID
from .topology_flex_algo_definition import TopologyFlexAlgoDefinition
from .topology_flex_algo_info import TopologyFlexAlgoInfo
from .topology_flex_algo_prefix_metric import TopologyFlexAlgoPrefixMetric
from .topology_inter_as_link_export import TopologyInterASLinkExport
from .topology_interconnection_domain_exp import TopologyInterconnectionDomainExp
from .topology_interconnection_export import TopologyInterconnectionExport
from .topology_isis_adj_sid_flags import TopologyISISAdjSIDFlags
from .topology_isis_prefix_attribute_flags import TopologyISISPrefixAttributeFlags
from .topology_label_range import TopologyLabelRange
from .topology_link_delay import TopologyLinkDelay
from .topology_link_end_export import TopologyLinkEndExport
from .topology_link_export import TopologyLinkExport
from .topology_link_metric import TopologyLinkMetric
from .topology_msd import TopologyMSD
from .topology_node_export import TopologyNodeExport
from .topology_node_flags import TopologyNodeFlags
from .topology_node_scope_attributes_export import TopologyNodeScopeAttributesExport
from .topology_osp_fv_2_prefix_attribute_flags import TopologyOSPFv2PrefixAttributeFlags
from .topology_osp_fv_3_prefix_attribute_flags import TopologyOSPFv3PrefixAttributeFlags
from .topology_ospf_adj_sid_flags import TopologyOSPFAdjSIDFlags
from .topology_prefix_attribute_flags import TopologyPrefixAttributeFlags
from .topology_prefix_export import TopologyPrefixExport
from .topology_prefix_igp_flags import TopologyPrefixIGPFlags
from .topology_prefix_s_rv_6_locator import TopologyPrefixSRv6Locator
from .topology_s_rv_6_capabilities import TopologySRv6Capabilities
from .topology_s_rv_6_end_xsid import TopologySRv6EndXSID
from .topology_s_rv_6_info import TopologySRv6Info
from .topology_s_rv_6_locator import TopologySRv6Locator
from .topology_s_rv_6_locator_info import TopologySRv6LocatorInfo
from .topology_s_rv_6_node_info import TopologySRv6NodeInfo
from .topology_s_rv_6lan_end_xsid import TopologySRv6LANEndXSID
from .topology_s_rv_6sid import TopologySRv6SID
from .topology_s_rv_6sid_structure import TopologySRv6SIDStructure
from .topology_sr_adjacency_sid import TopologySRAdjacencySID
from .topology_srlan_adjacency_sid import TopologySRLANAdjacencySID
from .topology_srmpls_capabilities import TopologySRMPLSCapabilities
from .topology_srmpls_info import TopologySRMPLSInfo
from .topology_srmpls_node_info import TopologySRMPLSNodeInfo
from .topology_srmpls_node_sid import TopologySRMPLSNodeSID
from .topology_srmpls_prefix_info import TopologySRMPLSPrefixInfo
from .topology_srmpls_prefix_sid import TopologySRMPLSPrefixSID
from .topology_srmpls_prefix_sid_flags import TopologySRMPLSPrefixSIDFlags
from .topology_te_router_id_conflict_export import TopologyTERouterIDConflictExport
from .topology_topology_export import TopologyTopologyExport
from .topology_topology_stats import TopologyTopologyStats

__all__ = (
    "BgpApiBGPPeerCreateRequest",
    "BgpApiBGPPeerUpdateRequest",
    "CustomCodeError",
    "CustomFieldError",
    "CustomPartSummary",
    "CustomSummary",
    "HistoryEntry",
    "HistoryEntryRequest",
    "MetricsWebBGPCheck",
    "MetricsWebDatabaseCheck",
    "MetricsWebHealthChecks",
    "MetricsWebHealthResponse",
    "MetricsWebLicensingCheck",
    "MetricsWebOutputsCheck",
    "MetricsWebTopologyCheck",
    "ModelsBGPPeer",
    "ModelsOutput",
    "ModelsPathAlgorithmParameter",
    "ModelsPathAlgorithmPart",
    "OutputApiOutputCreateRequest",
    "OutputApiOutputUpdateRequest",
    "PathcompAddressFamily",
    "PathcompAdjacencyProtection",
    "PathcompAlgorithmCoverage",
    "PathcompAlgorithmInconsistency",
    "PathcompAlgorithmInfo",
    "PathcompAlgorithmScope",
    "PathcompAlgorithmSummary",
    "PathcompApiAlgorithmAnswer",
    "PathcompApiCallEntry",
    "PathcompApiCallError",
    "PathcompApiCallLog",
    "PathcompApiCallRequest",
    "PathcompApiCallRequestParameters",
    "PathcompApiCallResult",
    "PathcompApiCallTime",
    "PathcompApiCheckResult",
    "PathcompApiDefinitionBody",
    "PathcompApiDefinitionDetails",
    "PathcompApiDefinitionProblem",
    "PathcompApiEnabledBody",
    "PathcompApiHistoryBody",
    "PathcompApiHistoryBodyRequest",
    "PathcompApiPartStats",
    "PathcompApiPartTime",
    "PathcompApiProblem",
    "PathcompApiProblemDetails",
    "PathcompApiRunTime",
    "PathcompApiTestRunBody",
    "PathcompApiTestRunBodyRequest",
    "PathcompApiTimeStats",
    "PathcompBorderDomain",
    "PathcompCarrier",
    "PathcompCode",
    "PathcompComputation",
    "PathcompConstraintReport",
    "PathcompConstraints",
    "PathcompCost",
    "PathcompCustomAlgorithmRun",
    "PathcompDataplane",
    "PathcompDepth",
    "PathcompDomainAlgorithms",
    "PathcompDomainLinkMetrics",
    "PathcompDomainVersion",
    "PathcompECMP",
    "PathcompEncoding",
    "PathcompEndpoint",
    "PathcompFAD",
    "PathcompHop",
    "PathcompHopLink",
    "PathcompInterpretation",
    "PathcompLabelByNextHop",
    "PathcompLinkRef",
    "PathcompLogEntry",
    "PathcompMaxCost",
    "PathcompMetric",
    "PathcompMetrics",
    "PathcompMinBandwidth",
    "PathcompNodeRef",
    "PathcompOptions",
    "PathcompOrigin",
    "PathcompPart",
    "PathcompPath",
    "PathcompRequest",
    "PathcompRequestParameters",
    "PathcompResponse",
    "PathcompResponseDetails",
    "PathcompRoute",
    "PathcompScope",
    "PathcompSegment",
    "PathcompSegmentEntry",
    "PathcompSegmentInput",
    "PathcompSegmentType",
    "PathcompSRMPLSSID",
    "PathcompSRv6SID",
    "PathcompTopologyVersion",
    "PathcompUSIDEncoding",
    "PathcompUSIDRef",
    "PathcompUSIDType",
    "PathcompWarning",
    "PathcompWarningDetails",
    "PathcompWaypoint",
    "PathcompWaypointReport",
    "RequestProblemDetails",
    "RequestProblemError",
    "TopologyAdjSIDFlags",
    "TopologyApiTopologyStatsResponse",
    "TopologyApiTopologyStatsResponseStats",
    "TopologyASLA",
    "TopologyBorderDomainExport",
    "TopologyBorderNodeExport",
    "TopologyConnectedSetExport",
    "TopologyDomainVersion",
    "TopologyEPESID",
    "TopologyEPESRv6SIDExport",
    "TopologyFlexAlgoDefinition",
    "TopologyFlexAlgoInfo",
    "TopologyFlexAlgoPrefixMetric",
    "TopologyInterASLinkExport",
    "TopologyInterconnectionDomainExp",
    "TopologyInterconnectionExport",
    "TopologyISISAdjSIDFlags",
    "TopologyISISPrefixAttributeFlags",
    "TopologyLabelRange",
    "TopologyLinkDelay",
    "TopologyLinkEndExport",
    "TopologyLinkExport",
    "TopologyLinkMetric",
    "TopologyMSD",
    "TopologyNodeExport",
    "TopologyNodeFlags",
    "TopologyNodeScopeAttributesExport",
    "TopologyOSPFAdjSIDFlags",
    "TopologyOSPFv2PrefixAttributeFlags",
    "TopologyOSPFv3PrefixAttributeFlags",
    "TopologyPrefixAttributeFlags",
    "TopologyPrefixExport",
    "TopologyPrefixIGPFlags",
    "TopologyPrefixSRv6Locator",
    "TopologySRAdjacencySID",
    "TopologySRLANAdjacencySID",
    "TopologySRMPLSCapabilities",
    "TopologySRMPLSInfo",
    "TopologySRMPLSNodeInfo",
    "TopologySRMPLSNodeSID",
    "TopologySRMPLSPrefixInfo",
    "TopologySRMPLSPrefixSID",
    "TopologySRMPLSPrefixSIDFlags",
    "TopologySRv6Capabilities",
    "TopologySRv6EndXSID",
    "TopologySRv6Info",
    "TopologySRv6LANEndXSID",
    "TopologySRv6Locator",
    "TopologySRv6LocatorInfo",
    "TopologySRv6NodeInfo",
    "TopologySRv6SID",
    "TopologySRv6SIDStructure",
    "TopologyTERouterIDConflictExport",
    "TopologyTopologyExport",
    "TopologyTopologyStats",
)
