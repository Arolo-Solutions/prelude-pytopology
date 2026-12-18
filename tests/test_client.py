from __future__ import annotations

from typing import Any

import httpx
import pytest
import respx

from prelude_topology import ApiError, RequestTimeout, TopologyEngine, Unreachable
from prelude_topology.types import Unset

from .conftest import URL, fixture, problem


def health(status: str) -> dict[str, Any]:
    """The body of /api/health, as Prelude TE answers it, in the given status."""
    body: dict[str, Any] = fixture("topology/health.json")
    return {**body, "status": status}


@respx.mock
def test_health_reads_an_ok(te: TopologyEngine) -> None:
    route = respx.get(f"{URL}/api/health").respond(200, json=health("ok"))

    reading = te.health()

    assert reading.status == "ok"
    assert reading.service == fixture("topology/health.json")["service"]
    assert route.calls.last.request.url.params["verbose"] == "true"


@respx.mock
def test_health_reads_the_503_of_a_down_instead_of_raising(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/health").respond(503, json=health("down"))

    assert te.health().status == "down"


@respx.mock
def test_a_503_elsewhere_still_raises(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology").mock(return_value=problem(503, "unavailable", "down"))

    with pytest.raises(ApiError) as raised:
        te.topology.list()

    assert raised.value.status == 503


@respx.mock
def test_metrics_are_the_prometheus_text(te: TopologyEngine) -> None:
    text = '# TYPE te_bgp_peers gauge\nte_bgp_peers{state="established"} 2\n'
    route = respx.get(f"{URL}/api/health/metrics").respond(200, text=text)

    assert te.metrics() == text
    assert route.calls.last.request.headers["Authorization"] == "Bearer test-token"


@respx.mock
def test_a_timeout_is_the_clients_own_error(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology").mock(side_effect=httpx.ReadTimeout("read timed out"))

    with pytest.raises(RequestTimeout) as raised:
        te.topology.list()

    assert raised.value.url == f"{URL}/api/topology"
    assert raised.value.timeout == 30.0


@respx.mock
def test_a_refused_connection_is_unreachable(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology").mock(side_effect=httpx.ConnectError("connection refused"))

    with pytest.raises(Unreachable) as raised:
        te.topology.list()

    assert "connection refused" in raised.value.reason


@respx.mock
def test_a_429_says_when_to_call_again(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology").mock(
        return_value=problem(429, "too_many_requests", "slow down", headers={"Retry-After": "60"})
    )

    with pytest.raises(ApiError) as raised:
        te.topology.list()

    assert raised.value.status == 429
    assert raised.value.retry_after == 60


def test_the_http_client_exists_from_the_start() -> None:
    client = TopologyEngine(URL, token="t")
    try:
        assert client._client._client is not None
    finally:
        client.close()


def test_a_trailing_slash_is_dropped() -> None:
    with TopologyEngine(f"{URL}/", token="t") as client:
        assert str(client._client.get_httpx_client().base_url) == f"{URL}"


@respx.mock
def test_health_without_verbose_has_no_checks(te: TopologyEngine) -> None:
    route = respx.get(f"{URL}/api/health").respond(200, json=fixture("topology/health-short.json"))

    reading = te.health(verbose=False)

    assert isinstance(reading.checks, Unset)
    assert route.calls.last.request.url.params["verbose"] == "false"
