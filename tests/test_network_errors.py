"""The network errors are typed from the cause httpx chains under its error."""

from __future__ import annotations

import socket
import ssl
from collections.abc import Callable

import httpx
import pytest
import respx

from prelude_topology import (
    ConnectionRefused,
    NameNotResolved,
    RequestTimeout,
    TLSFailed,
    TLSUntrusted,
    TopologyEngine,
    Unreachable,
)

from .conftest import URL


@pytest.fixture
def network(monkeypatch: pytest.MonkeyPatch) -> Callable[[BaseException], None]:
    """Make every request fail on the network with the given error, chained as httpx
    chains it: httpx's error over httpcore's over the socket's or ssl's.

    Not respx: it raises a side effect again with ``raise ... from``, which replaces the
    chained cause the client reads.
    """

    def fail_with(cause: BaseException) -> None:
        def handle_request(self: httpx.HTTPTransport, request: httpx.Request) -> httpx.Response:
            if isinstance(cause, httpx.TransportError):
                raise cause
            try:
                try:
                    raise cause
                except BaseException as socket_error:
                    raise OSError("httpcore") from socket_error
            except OSError as httpcore_error:
                raise httpx.ConnectError(str(cause), request=request) from httpcore_error

        monkeypatch.setattr(httpx.HTTPTransport, "handle_request", handle_request)

    return fail_with


@pytest.mark.parametrize(
    ("cause", "expected"),
    [
        (ConnectionRefusedError(61, "Connection refused"), ConnectionRefused),
        (socket.gaierror(8, "nodename nor servname provided, or not known"), NameNotResolved),
        (ssl.SSLCertVerificationError(1, "certificate verify failed"), TLSUntrusted),
        (ssl.SSLError(1, "wrong version number"), TLSFailed),
        (ConnectionResetError(54, "Connection reset by peer"), Unreachable),
    ],
)
def test_the_cause_chooses_the_class(
    te: TopologyEngine,
    network: Callable[[BaseException], None],
    cause: BaseException,
    expected: type[Unreachable],
) -> None:
    network(cause)

    with pytest.raises(Unreachable) as raised:
        te.bgp_peers.list()

    assert type(raised.value) is expected
    assert raised.value.url == f"{URL}/api/bgp/peers"


def test_the_cause_is_found_deep_in_the_chain(
    te: TopologyEngine,
    network: Callable[[BaseException], None],
) -> None:
    inner = httpx.ConnectError("httpcore")
    inner.__context__ = ConnectionRefusedError(61, "Connection refused")
    # The socket error only as the context, as when httpx raises while handling it
    network(inner)

    with pytest.raises(ConnectionRefused):
        te.bgp_peers.list()


def test_a_real_refused_connection() -> None:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    client = TopologyEngine(f"https://127.0.0.1:{port}", token="t", timeout=2)
    with client, pytest.raises(ConnectionRefused):
        client.bgp_peers.list()


@pytest.mark.parametrize(
    ("error", "phase"),
    [
        (httpx.ConnectTimeout("connect"), "connect"),
        (httpx.ReadTimeout("read"), "read"),
        (httpx.WriteTimeout("write"), "write"),
        (httpx.PoolTimeout("pool"), "pool"),
    ],
)
@respx.mock
def test_a_timeout_says_where_it_ran_out(te: TopologyEngine, error: httpx.TimeoutException, phase: str) -> None:
    respx.get(f"{URL}/api/bgp/peers").mock(side_effect=error)

    with pytest.raises(RequestTimeout) as raised:
        te.bgp_peers.list()

    assert raised.value.phase == phase
    assert ("took no connection" in str(raised.value)) is (phase == "connect")


def test_a_chain_that_loops_ends_on_unreachable(
    te: TopologyEngine,
    network: Callable[[BaseException], None],
) -> None:
    first = OSError("first")
    second = OSError("second")
    first.__context__, second.__context__ = second, first
    network(first)

    with pytest.raises(Unreachable) as raised:
        te.bgp_peers.list()

    assert type(raised.value) is Unreachable
