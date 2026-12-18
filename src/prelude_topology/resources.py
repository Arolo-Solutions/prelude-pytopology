"""What a client does with Prelude TE, one class per resource.

Each method calls the generated client, raises an :mod:`~prelude_topology.errors`
exception on a refusal, and returns the object of the API as generated
(:mod:`prelude_topology.types`).

A body is given either as the generated object (``PathcompRequest``...) or as a
dictionary keyed by the JSON names of the API, hyphens included
(``{"address-family": "ipv4"}``): the dictionary is read with the object's
``from_dict``, its unknown keys sent as they are.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any, Protocol, TypeVar, cast

from ._generated.api.topology_engine_bgp import (
    bgp_peer_create,
    bgp_peer_delete,
    bgp_peer_list,
    bgp_peer_retrieve,
    bgp_peer_update,
)
from ._generated.api.topology_engine_outputs import (
    output_create,
    output_delete,
    output_list,
    output_retrieve,
    output_update,
)
from ._generated.api.topology_engine_path_algorithms import (
    path_computation_custom_algorithm_calls,
    path_computation_custom_algorithm_check,
    path_computation_custom_algorithm_create,
    path_computation_custom_algorithm_delete,
    path_computation_custom_algorithm_enabled,
    path_computation_custom_algorithm_retrieve,
    path_computation_custom_algorithm_test,
    path_computation_custom_algorithm_update,
)
from ._generated.api.topology_engine_path_computation import (
    path_computation,
    path_computation_custom_algorithm_list,
    path_computation_domain_algorithms,
    path_computation_history_add,
    path_computation_history_clear,
    path_computation_history_list,
)
from ._generated.api.topology_engine_topology import (
    topology,
    topology_domain,
    topology_interconnections,
    topology_link_retrieve,
    topology_node_retrieve,
    topology_stats,
)
from ._generated.client import AuthenticatedClient
from ._generated.types import UNSET, Response
from .errors import raise_for
from .types import (
    BgpApiBGPPeerCreateRequest,
    BgpApiBGPPeerUpdateRequest,
    CustomSummary,
    HistoryEntry,
    ModelsBGPPeer,
    ModelsOutput,
    OutputApiOutputCreateRequest,
    OutputApiOutputUpdateRequest,
    PathcompApiAlgorithmAnswer,
    PathcompApiCallLog,
    PathcompApiCheckResult,
    PathcompApiDefinitionBody,
    PathcompApiEnabledBody,
    PathcompApiHistoryBody,
    PathcompApiHistoryBodyRequest,
    PathcompApiTestRunBody,
    PathcompApiTestRunBodyRequest,
    PathcompDomainAlgorithms,
    PathcompRequest,
    PathcompResponse,
    TopologyApiTopologyStatsResponse,
    TopologyInterconnectionExport,
    TopologyLinkExport,
    TopologyNodeExport,
    TopologyTopologyExport,
)

T = TypeVar("T")
B = TypeVar("B", bound="_Body")


class _Body(Protocol):
    @classmethod
    def from_dict(cls: type[B], src_dict: Mapping[str, Any]) -> B: ...

    def to_dict(self) -> dict[str, Any]: ...


def _unwrap(response: Response[Any], kind: type[T]) -> T:
    """The object a successful answer carries, or the error it stands for."""
    if response.status_code >= 400:
        raise_for(response.status_code, response.content, response.headers)
    return cast(T, response.parsed)


def _no_content(response: Response[Any]) -> None:
    if response.status_code >= 400:
        raise_for(response.status_code, response.content, response.headers)


def _body(kind: type[B], value: B | Mapping[str, Any]) -> B:
    """The generated object of a body given as itself or as a dictionary of its JSON.

    A dictionary without a member the API requires raises :class:`ValueError` naming it,
    before anything is sent (the generated ``from_dict`` would raise a bare ``KeyError``)."""
    if isinstance(value, kind):
        return value
    try:
        return kind.from_dict(dict(cast(Mapping[str, Any], value)))
    except KeyError as missing:
        raise ValueError(f"{kind.__name__}: the member {missing.args[0]!r} is required") from None


def _json(value: Any) -> dict[str, Any]:
    """The JSON object of a body given as a generated object or as a dictionary."""
    if isinstance(value, Mapping):
        return dict(value)
    return cast(dict[str, Any], value.to_dict())


def _domains(domains: str | Iterable[str] | None) -> list[str] | Any:
    if domains is None:
        return UNSET
    return [domains] if isinstance(domains, str) else list(domains)


class Topology:
    """The topology the TE learns through BGP-LS, one per IGP domain."""

    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def list(self) -> list[TopologyTopologyExport]:
        """The topology of every domain: nodes, links and prefixes."""
        return _unwrap(topology.sync_detailed(client=self._client), list)

    def get(self, domain: str) -> TopologyTopologyExport:
        """The topology of one domain, by the name :meth:`stats` lists."""
        return _unwrap(topology_domain.sync_detailed(domain, client=self._client), TopologyTopologyExport)

    def node(self, domain: str, node: str) -> TopologyNodeExport:
        """One node of a domain, by its SafeID."""
        response = topology_node_retrieve.sync_detailed(domain, node, client=self._client)
        return _unwrap(response, TopologyNodeExport)

    def link(self, domain: str, link: str) -> TopologyLinkExport:
        """One link of a domain, by its SafeID."""
        response = topology_link_retrieve.sync_detailed(domain, link, client=self._client)
        return _unwrap(response, TopologyLinkExport)

    def stats(self) -> TopologyApiTopologyStatsResponse:
        """The domains and the counts of each."""
        return _unwrap(topology_stats.sync_detailed(client=self._client), TopologyApiTopologyStatsResponse)

    def interconnections(self) -> TopologyInterconnectionExport:
        """How the domains connect: their connected sets, the border nodes, the
        inter-AS links learned through BGP-LS EPE with their EPE SIDs, the TE
        router ID conflicts."""
        response = topology_interconnections.sync_detailed(client=self._client)
        return _unwrap(response, TopologyInterconnectionExport)


class PathComputation:
    """The path computation (PCE): compute a path, resolve a segment list, run a
    custom algorithm, on the current topology."""

    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def compute(self, request: PathcompRequest | Mapping[str, Any]) -> PathcompResponse:
        """Compute a path (``computation`` ``dynamic``), resolve a segment list
        (``explicit``) or run a custom algorithm (``custom-algorithm``).

        A valid request with no answer (``no-path``, ``unknown-domain``,
        ``endpoint-not-found``...) raises
        :class:`~prelude_topology.errors.UnprocessableError`, an invalid one
        :class:`~prelude_topology.errors.ValidationError`, a computation past the
        TE's ``request-timeout`` a :class:`~prelude_topology.errors.ServerError`
        whose code is ``timeout``. ``error.code`` says which, ``error.details``
        what about."""
        body = _body(PathcompRequest, request)
        return _unwrap(path_computation.sync_detailed(client=self._client, body=body), PathcompResponse)

    def algorithms(self, domain: str) -> PathcompDomainAlgorithms:
        """The algorithms usable in a domain: the winning FAD of each, its
        native metric, the participating nodes and usable links per dataplane,
        the SR-MPLS and SRv6 coverage, the inconsistencies."""
        response = path_computation_domain_algorithms.sync_detailed(domain, client=self._client)
        return _unwrap(response, PathcompDomainAlgorithms)

    def history(self, domains: str | Iterable[str] | None = None) -> list[HistoryEntry]:
        """The token user's last requests, newest first, only those of
        ``domains`` when given."""
        response = path_computation_history_list.sync_detailed(client=self._client, domain=_domains(domains))
        return _unwrap(response, list)

    def add_history(
        self, request: PathcompRequest | Mapping[str, Any], status: int, code: str | None = None
    ) -> HistoryEntry | None:
        """Put a request at the top of the token user's history with its
        outcome: the HTTP ``status`` of its answer and the problem ``code``
        (``None`` for an answer). An identical request moves to the top. Returns
        ``None`` when the TE keeps no history (``history-size`` 0)."""
        body = PathcompApiHistoryBody(
            request=PathcompApiHistoryBodyRequest.from_dict(_json(request)),
            status=status,
            code=code if code is not None else UNSET,
        )
        response = path_computation_history_add.sync_detailed(client=self._client, body=body)
        if response.status_code == 204:
            return None
        return _unwrap(response, HistoryEntry)

    def clear_history(self, domains: str | Iterable[str] | None = None) -> None:
        """Remove the token user's requests, only those of ``domains`` when given."""
        response = path_computation_history_clear.sync_detailed(client=self._client, domain=_domains(domains))
        _no_content(response)


class CustomAlgorithms:
    """The custom algorithms: code the TE runs to compute a path, written in its
    editor or sent here, versioned at each save."""

    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def list(self) -> list[CustomSummary]:
        """The enabled custom algorithms, those a request can run, without their code."""
        return _unwrap(path_computation_custom_algorithm_list.sync_detailed(client=self._client), list)

    def get(self, name: str) -> PathcompApiAlgorithmAnswer:
        """One custom algorithm, enabled or not, its code and ``version``
        included, with the run-time counters of that version when ``monitor`` is on."""
        response = path_computation_custom_algorithm_retrieve.sync_detailed(name, client=self._client)
        return _unwrap(response, PathcompApiAlgorithmAnswer)

    def create(self, definition: PathcompApiDefinitionBody | Mapping[str, Any]) -> PathcompApiAlgorithmAnswer:
        """Save a new custom algorithm, at version 1; disabled unless the
        definition says ``enabled``. A definition the checks refuse raises
        :class:`~prelude_topology.errors.ValidationError`: each faulty member is
        in ``problems`` (a parameter with its ``parameter``, ``name`` and
        ``field``), the compiler's errors in ``details["code-errors"]``."""
        body = _body(PathcompApiDefinitionBody, definition)
        response = path_computation_custom_algorithm_create.sync_detailed(client=self._client, body=body)
        return _unwrap(response, PathcompApiAlgorithmAnswer)

    def update(
        self, name: str, definition: PathcompApiDefinitionBody | Mapping[str, Any], *, version: int | None = None
    ) -> PathcompApiAlgorithmAnswer:
        """Replace the definition of a custom algorithm, which bumps its version.
        Without ``enabled`` in the definition, the stored state is kept.

        ``version``, the one the caller read, makes the save conditional: a
        :class:`~prelude_topology.errors.ConflictError` if the algorithm changed
        since. Without it, whatever version is stored is replaced."""
        body = _body(PathcompApiDefinitionBody, definition)
        response = path_computation_custom_algorithm_update.sync_detailed(
            name, client=self._client, body=body, if_match=f'"{version}"' if version is not None else UNSET
        )
        return _unwrap(response, PathcompApiAlgorithmAnswer)

    def set_enabled(self, name: str, enabled: bool) -> PathcompApiAlgorithmAnswer:
        """Enable or disable a custom algorithm, a change of state that makes no
        version. A disabled algorithm cannot be run."""
        body = PathcompApiEnabledBody(enabled=enabled)
        response = path_computation_custom_algorithm_enabled.sync_detailed(name, client=self._client, body=body)
        return _unwrap(response, PathcompApiAlgorithmAnswer)

    def delete(self, name: str) -> None:
        """Delete a custom algorithm."""
        _no_content(path_computation_custom_algorithm_delete.sync_detailed(name, client=self._client))

    def calls(
        self, name: str, *, status: str | None = None, sort: str | None = None, limit: int | None = None
    ) -> PathcompApiCallLog:
        """The call log of the current version of a custom algorithm with
        ``monitor`` on, newest first: kept in memory by this TE instance.
        ``status`` is ``ok`` or ``failed``, ``sort`` ``newest`` or ``slowest``."""
        response = path_computation_custom_algorithm_calls.sync_detailed(
            name,
            client=self._client,
            status=status if status is not None else UNSET,
            sort=sort if sort is not None else UNSET,
            limit=limit if limit is not None else UNSET,
        )
        return _unwrap(response, PathcompApiCallLog)

    def check(self, definition: PathcompApiDefinitionBody | Mapping[str, Any]) -> PathcompApiCheckResult:
        """Run the checks of a save without saving: the same
        :class:`~prelude_topology.errors.ValidationError` as :meth:`create`, except
        that a name already taken is not checked."""
        body = _body(PathcompApiDefinitionBody, definition)
        response = path_computation_custom_algorithm_check.sync_detailed(client=self._client, body=body)
        return _unwrap(response, PathcompApiCheckResult)

    def test(
        self,
        definition: PathcompApiDefinitionBody | Mapping[str, Any],
        request: PathcompRequest | Mapping[str, Any],
    ) -> PathcompResponse:
        """Run a definition, saved or not, on a request, as
        :meth:`PathComputation.compute` would with a custom algorithm: the answer
        with its logs, or the error of a compute. The errors of the definition
        are on ``#/definition/...``, those of the request on ``#/request/...``."""
        body = PathcompApiTestRunBody(
            definition=_body(PathcompApiDefinitionBody, definition),
            request=PathcompApiTestRunBodyRequest.from_dict(_json(request)),
        )
        response = path_computation_custom_algorithm_test.sync_detailed(client=self._client, body=body)
        return _unwrap(response, PathcompResponse)


class BgpPeers:
    """The BGP-LS peers the TE learns the topology from."""

    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def list(self) -> list[ModelsBGPPeer]:
        """Every peer, with its session state and counters."""
        return _unwrap(bgp_peer_list.sync_detailed(client=self._client), list)

    def get(self, peer_id: int) -> ModelsBGPPeer:
        """One peer."""
        return _unwrap(bgp_peer_retrieve.sync_detailed(peer_id, client=self._client), ModelsBGPPeer)

    def create(self, peer: BgpApiBGPPeerCreateRequest | Mapping[str, Any]) -> ModelsBGPPeer:
        """A new peer: ``name``, ``peer-address`` and ``user-peer-as`` (``"65000"`` or
        ``"1.0"``) are required. ``auth-password`` is stored encrypted and never read back."""
        body = _body(BgpApiBGPPeerCreateRequest, peer)
        return _unwrap(bgp_peer_create.sync_detailed(client=self._client, body=body), ModelsBGPPeer)

    def update(self, peer_id: int, peer: BgpApiBGPPeerUpdateRequest | Mapping[str, Any]) -> ModelsBGPPeer:
        """Replace the configuration of a peer: a member left out is reset, not kept, except
        ``auth-password``, kept when empty. Send the whole configuration, as for :meth:`create`."""
        body = _body(BgpApiBGPPeerUpdateRequest, peer)
        return _unwrap(bgp_peer_update.sync_detailed(peer_id, client=self._client, body=body), ModelsBGPPeer)

    def delete(self, peer_id: int) -> None:
        """Remove a peer: its session is closed."""
        _no_content(bgp_peer_delete.sync_detailed(peer_id, client=self._client))


class Outputs:
    """The outputs the TE publishes the topology to (NATS...)."""

    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def list(self) -> list[ModelsOutput]:
        """Every output, with its connection state."""
        return _unwrap(output_list.sync_detailed(client=self._client), list)

    def get(self, output_id: int) -> ModelsOutput:
        """One output."""
        return _unwrap(output_retrieve.sync_detailed(output_id, client=self._client), ModelsOutput)

    def create(self, output: OutputApiOutputCreateRequest | Mapping[str, Any]) -> ModelsOutput:
        """A new output: ``name``, ``type`` and ``connection-url`` are required. ``nkey-seed`` is
        stored encrypted and never read back."""
        body = _body(OutputApiOutputCreateRequest, output)
        return _unwrap(output_create.sync_detailed(client=self._client, body=body), ModelsOutput)

    def update(self, output_id: int, output: OutputApiOutputUpdateRequest | Mapping[str, Any]) -> ModelsOutput:
        """Replace the configuration of an output: a member left out is reset, not kept, except
        ``nkey-seed``, kept when empty. Send the whole configuration, as for :meth:`create`."""
        body = _body(OutputApiOutputUpdateRequest, output)
        return _unwrap(output_update.sync_detailed(output_id, client=self._client, body=body), ModelsOutput)

    def delete(self, output_id: int) -> None:
        """Remove an output: its connection is closed."""
        _no_content(output_delete.sync_detailed(output_id, client=self._client))
