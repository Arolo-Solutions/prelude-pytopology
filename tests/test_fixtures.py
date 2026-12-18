"""The client against responses recorded from Prelude TE: every answer is read into
its object and written back unchanged, every refusal raises the error of its status.

The PCE exchanges come from the HTTP handlers of the TE (method, path, status and
body); the topology bodies from its exports, encoded as its handlers encode them.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any

import httpx
import pytest
import respx

from prelude_topology import ApiError, TopologyEngine, ValidationError
from prelude_topology.errors import NotFoundError, UnprocessableError

from .conftest import FIXTURES, REQUEST, URL, fixture

DEFINITION: dict[str, Any] = {"name": "x", "capabilities": ["sr-mpls"]}

# The client call of each PCE route: (method, path pattern) -> call.
CALLS: list[tuple[str, str, Callable[[TopologyEngine, re.Match[str]], Any]]] = [
    ("post", r"/api/path-computation", lambda te, m: te.path_computation.compute(REQUEST)),
    (
        "get",
        r"/api/path-computation/domains/(?P<d>[^/]+)/algorithms",
        lambda te, m: te.path_computation.algorithms(m["d"]),
    ),
    ("get", r"/api/path-computation/custom-algorithms", lambda te, m: te.custom_algorithms.list()),
    ("post", r"/api/path-computation/custom-algorithms", lambda te, m: te.custom_algorithms.create(DEFINITION)),
    ("post", r"/api/path-computation/custom-algorithms/check", lambda te, m: te.custom_algorithms.check(DEFINITION)),
    (
        "post",
        r"/api/path-computation/custom-algorithms/test",
        lambda te, m: te.custom_algorithms.test(DEFINITION, REQUEST),
    ),
    (
        "get",
        r"/api/path-computation/custom-algorithms/(?P<n>[^/]+)/calls",
        lambda te, m: te.custom_algorithms.calls(m["n"]),
    ),
    (
        "put",
        r"/api/path-computation/custom-algorithms/(?P<n>[^/]+)/enabled",
        lambda te, m: te.custom_algorithms.set_enabled(m["n"], True),
    ),
    ("get", r"/api/path-computation/custom-algorithms/(?P<n>[^/]+)", lambda te, m: te.custom_algorithms.get(m["n"])),
    (
        "put",
        r"/api/path-computation/custom-algorithms/(?P<n>[^/]+)",
        lambda te, m: te.custom_algorithms.update(m["n"], DEFINITION),
    ),
    ("get", r"/api/path-computation/history", lambda te, m: te.path_computation.history()),
    ("post", r"/api/path-computation/history", lambda te, m: te.path_computation.add_history(REQUEST, 200)),
]

ERRORS: dict[int, type[ApiError]] = {400: ValidationError, 404: NotFoundError, 422: UnprocessableError}

PCE = sorted(path.name for path in (FIXTURES / "pce").glob("*.json"))


def _call(exchange: dict[str, Any]) -> Callable[[TopologyEngine], Any]:
    for method, pattern, call in CALLS:
        match = re.fullmatch(pattern, exchange["path"])
        if method == exchange["method"] and match:
            return lambda te: call(te, match)
    raise AssertionError(f"no call for {exchange['method']} {exchange['path']}")


def _written_back(parsed: Any) -> Any:
    return [item.to_dict() for item in parsed] if isinstance(parsed, list) else parsed.to_dict()


@respx.mock
@pytest.mark.parametrize("name", PCE)
def test_each_pce_exchange(te: TopologyEngine, name: str) -> None:
    exchange = fixture(f"pce/{name}")
    status, body = exchange["status"], exchange["body"]
    headers = {"Content-Type": "application/problem+json" if status >= 400 else "application/json"}
    respx.route(method=exchange["method"].upper(), url=f"{URL}{exchange['path']}").mock(
        return_value=httpx.Response(status, json=body, headers=headers)
    )
    call = _call(exchange)

    if status < 400:
        assert _written_back(call(te)) == body
        return
    with pytest.raises(ERRORS[status]) as raised:
        call(te)
    assert raised.value.code == body["code"]
    assert raised.value.message == body["detail"]
    assert raised.value.body == body


@respx.mock
@pytest.mark.parametrize(
    ("name", "path", "call"),
    [
        ("topology-domain.json", "/api/topology/domains/300", lambda te: te.topology.get("300")),
        ("node.json", "/api/topology/domains/100/nodes/n1", lambda te: te.topology.node("100", "n1")),
        ("link.json", "/api/topology/domains/100/links/l1", lambda te: te.topology.link("100", "l1")),
        ("stats.json", "/api/topology/stats", lambda te: te.topology.stats()),
        ("interconnections.json", "/api/topology/interconnections", lambda te: te.topology.interconnections()),
        ("interconnections-epe.json", "/api/topology/interconnections", lambda te: te.topology.interconnections()),
        ("bgp-peer.json", "/api/bgp/peers/1", lambda te: te.bgp_peers.get(1)),
        ("output-connected.json", "/api/outputs/1", lambda te: te.outputs.get(1)),
        ("output-never-connected.json", "/api/outputs/1", lambda te: te.outputs.get(1)),
        ("health.json", "/api/health", lambda te: te.health()),
        ("health-short.json", "/api/health", lambda te: te.health(verbose=False)),
    ],
)
def test_each_topology_answer(te: TopologyEngine, name: str, path: str, call: Callable[[TopologyEngine], Any]) -> None:
    body = fixture(f"topology/{name}")
    respx.get(f"{URL}{path}").respond(200, json=body)

    assert call(te).to_dict() == body


@respx.mock
def test_the_topology_of_every_domain(te: TopologyEngine) -> None:
    body = [fixture("topology/topology-all.json"), fixture("topology/topology-domain.json")]
    respx.get(f"{URL}/api/topology").respond(200, json=body)

    assert [export.to_dict() for export in te.topology.list()] == body


def test_a_node_known_only_by_its_links_has_no_peers() -> None:
    from prelude_topology.types import TopologyTopologyExport

    export = TopologyTopologyExport.from_dict(fixture("topology/topology-all.json"))

    assert any(node.source_peers is None for node in export.nodes)
