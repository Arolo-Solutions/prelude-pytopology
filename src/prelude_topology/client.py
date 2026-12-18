"""The entry point: one :class:`TopologyEngine` per Prelude TE instance."""

from __future__ import annotations

import socket
import ssl
from types import TracebackType

import httpx

from ._generated.api.topology_engine_health import health as health_api
from ._generated.api.topology_engine_health import health_metrics as health_metrics_api
from ._generated.client import AuthenticatedClient
from .errors import (
    ConnectionRefused,
    NameNotResolved,
    RequestTimeout,
    TLSFailed,
    TLSUntrusted,
    Unreachable,
    raise_for,
)
from .resources import BgpPeers, CustomAlgorithms, Outputs, PathComputation, Topology, _unwrap
from .types import MetricsWebHealthResponse

__all__ = ["TopologyEngine"]


# /api/health answers 503 with its usual body when the TE is down: that is a
# reading, not a refusal.
_HEALTH_PATH = "/api/health"


def _raise_on_refusal(response: httpx.Response) -> None:
    """Raise the error of a refusal before the generated client parses it: it
    reads the body of every status the specification declares as JSON, and
    fails on any other body (a proxy's error page, an empty answer)."""
    if response.status_code == 503 and response.request.url.path.endswith(_HEALTH_PATH):
        return
    if response.status_code >= 400:
        response.read()
        raise_for(response.status_code, response.content, response.headers)


_TIMEOUT_PHASES: dict[type[httpx.TimeoutException], str] = {
    httpx.ConnectTimeout: "connect",
    httpx.ReadTimeout: "read",
    httpx.WriteTimeout: "write",
    httpx.PoolTimeout: "pool",
}


def _unreachable(url: str, error: httpx.TransportError) -> Unreachable:
    """The :class:`Unreachable` that says why, read from the cause httpx chains under
    its error (the socket's or the ssl module's), never from the message."""
    reason = str(error) or type(error).__name__
    pending: list[BaseException] = [error]
    seen: set[int] = set()
    while pending:
        cause = pending.pop(0)
        if id(cause) in seen:  # a chain can loop back on itself
            continue
        seen.add(id(cause))
        if isinstance(cause, ssl.SSLCertVerificationError):
            return TLSUntrusted(url, reason)
        if isinstance(cause, ssl.SSLError):
            return TLSFailed(url, reason)
        if isinstance(cause, socket.gaierror):
            return NameNotResolved(url, reason)
        if isinstance(cause, ConnectionRefusedError):
            return ConnectionRefused(url, reason)
        pending.extend(link for link in (cause.__cause__, cause.__context__) if link is not None)
    return Unreachable(url, reason)


class _Transport(httpx.BaseTransport):
    """Turns httpx's network errors into the client's own, so that a caller
    never imports httpx to catch them."""

    def __init__(self, inner: httpx.BaseTransport) -> None:
        self._inner = inner

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        try:
            return self._inner.handle_request(request)
        except httpx.TimeoutException as error:
            phase = _TIMEOUT_PHASES.get(type(error), "read")
            timeouts = request.extensions.get("timeout") or {}
            raise RequestTimeout(str(request.url), timeouts.get(phase), phase) from error
        except httpx.TransportError as error:
            raise _unreachable(str(request.url), error) from error

    def close(self) -> None:
        self._inner.close()


class TopologyEngine:
    """A client of one Prelude TE instance, authenticated by an API token.

    ::

        te = TopologyEngine("https://te.example.com", token="...")
        for domain in te.topology.stats().domains:
            print(domain)
        answer = te.path_computation.compute({
            "domain": "core",
            "source": {"node": "pe1"},
            "destination": {"node": "pe2"},
        })

    ``verify`` is passed to httpx: ``False`` for a lab certificate, a CA bundle
    path, or an :class:`ssl.SSLContext`.
    """

    def __init__(
        self,
        url: str,
        token: str,
        *,
        verify: bool | str | ssl.SSLContext = True,
        timeout: float = 30.0,
    ) -> None:
        base_url = url.rstrip("/")
        self._client = AuthenticatedClient(
            base_url=base_url, token=token, verify_ssl=verify, raise_on_unexpected_status=False
        )
        # Created here, not on the first call: two threads would otherwise each
        # build one, and one of the two pools would leak.
        self._client.set_httpx_client(
            httpx.Client(
                base_url=base_url,
                headers={"Authorization": f"Bearer {token}"},
                timeout=httpx.Timeout(timeout),
                transport=_Transport(httpx.HTTPTransport(verify=verify)),
                event_hooks={"response": [_raise_on_refusal]},
            )
        )
        self.topology = Topology(self._client)
        self.path_computation = PathComputation(self._client)
        self.custom_algorithms = CustomAlgorithms(self._client)
        self.bgp_peers = BgpPeers(self._client)
        self.outputs = Outputs(self._client)

    def health(self, *, verbose: bool = True) -> MetricsWebHealthResponse:
        """The TE's own reading of its health (``ok``, ``degraded`` or ``down``)
        with a check per subsystem (database, BGP, topology, outputs,
        licensing), the same on a 200 as on the 503 of a ``down``.
        ``verbose=False`` leaves the checks out. Public: it proves nothing of
        the token (:meth:`metrics` does)."""
        response = health_api.sync_detailed(client=self._client, verbose=verbose)
        if response.parsed is None:
            raise_for(response.status_code, response.content, response.headers)
        return response.parsed

    def metrics(self) -> str:
        """The metrics of the TE in the Prometheus text format: BGP peers per
        state, topology counts per domain, outputs, licensing, path computation
        (``te_pathcomp_*``)."""
        return _unwrap(health_metrics_api.sync_detailed(client=self._client), str)

    def close(self) -> None:
        """Close the HTTP connections."""
        self._client.get_httpx_client().close()

    def __enter__(self) -> TopologyEngine:
        return self

    def __exit__(
        self, kind: type[BaseException] | None, error: BaseException | None, traceback: TracebackType | None
    ) -> None:
        self.close()
