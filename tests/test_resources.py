from __future__ import annotations

import json
from typing import Any

import pytest
import respx

from prelude_topology import TopologyEngine
from prelude_topology.types import PathcompApiDefinitionBody, PathcompRequest, Unset

from .conftest import REQUEST, URL, algorithm, answer, fixture


def sent(route: respx.Route) -> Any:
    return json.loads(route.calls.last.request.content)


# Topology


@respx.mock
def test_topology_reads_a_domain(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology/domains/300").respond(200, json=fixture("topology/topology-domain.json"))

    export = te.topology.get("300")

    assert export.domain == "300"
    assert export.nodes
    assert export.links


@respx.mock
def test_topology_stats_name_the_domains(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology/stats").respond(200, json=fixture("topology/stats.json"))

    assert sorted(te.topology.stats().domains) == ["100", "200", "300"]


@respx.mock
def test_a_node_and_a_link_are_read_by_their_safe_id(te: TopologyEngine) -> None:
    node = respx.get(f"{URL}/api/topology/domains/100/nodes/n1").respond(200, json=fixture("topology/node.json"))
    link = respx.get(f"{URL}/api/topology/domains/100/links/l1").respond(200, json=fixture("topology/link.json"))

    assert te.topology.node("100", "n1").name
    assert te.topology.link("100", "l1").local_node_key

    assert node.called
    assert link.called


# Path computation


@respx.mock
def test_compute_sends_the_request_as_given(te: TopologyEngine) -> None:
    route = respx.post(f"{URL}/api/path-computation").respond(200, json=answer())

    response = te.path_computation.compute(REQUEST)

    assert sent(route) == REQUEST
    assert response.computation == "dynamic"
    assert response.dataplane == "sr-mpls"
    assert not isinstance(response.atomic_path, Unset)
    assert [hop.domain for hop in response.atomic_path.hops] == ["100"] * len(response.atomic_path.hops)


@respx.mock
def test_compute_takes_the_generated_request_too(te: TopologyEngine) -> None:
    route = respx.post(f"{URL}/api/path-computation").respond(200, json=answer())

    te.path_computation.compute(PathcompRequest.from_dict(REQUEST))

    assert sent(route) == REQUEST


@respx.mock
def test_compute_keeps_the_keys_the_specification_does_not_know(te: TopologyEngine) -> None:
    route = respx.post(f"{URL}/api/path-computation").respond(200, json=answer())

    te.path_computation.compute({**REQUEST, "future-member": 1})

    assert sent(route)["future-member"] == 1


@respx.mock
def test_history_filters_on_repeated_domains(te: TopologyEngine) -> None:
    route = respx.get(f"{URL}/api/path-computation/history").respond(
        200, json=fixture("pce/38-history-list.json")["body"]
    )

    entries = te.path_computation.history(["100", "200"])
    te.path_computation.history("100")
    te.path_computation.history()

    assert {entry.code for entry in entries} == {"no-path", None}
    first, second, third = (call.request.url.params for call in route.calls)
    assert first.get_list("domain") == ["100", "200"]
    assert second.get_list("domain") == ["100"]
    assert "domain" not in third


@respx.mock
def test_add_history_sends_the_outcome(te: TopologyEngine) -> None:
    route = respx.post(f"{URL}/api/path-computation/history").respond(
        201, json=fixture("pce/36-history-add-code.json")["body"]
    )

    entry = te.path_computation.add_history(REQUEST, 422, "no-path")

    assert sent(route) == {"request": REQUEST, "status": 422, "code": "no-path"}
    assert entry is not None
    assert entry.status == 422


@respx.mock
def test_add_history_without_history_is_none(te: TopologyEngine) -> None:
    route = respx.post(f"{URL}/api/path-computation/history").respond(204)

    assert te.path_computation.add_history(REQUEST, 200) is None
    assert "code" not in sent(route)


@respx.mock
def test_clear_history(te: TopologyEngine) -> None:
    route = respx.delete(f"{URL}/api/path-computation/history").respond(204)

    te.path_computation.clear_history("100")

    assert route.calls.last.request.url.params.get_list("domain") == ["100"]


# Custom algorithms


@respx.mock
def test_create_sends_the_definition(te: TopologyEngine) -> None:
    definition = {"name": "low-delay", "capabilities": ["sr-mpls"], "atomic-path": {"enabled": True, "source": "x"}}
    route = respx.post(f"{URL}/api/path-computation/custom-algorithms").respond(201, json=algorithm())

    te.custom_algorithms.create(definition)

    assert sent(route) == definition


@respx.mock
def test_update_is_conditional_on_the_version_given(te: TopologyEngine) -> None:
    route = respx.put(f"{URL}/api/path-computation/custom-algorithms/watched").respond(200, json=algorithm())

    te.custom_algorithms.update("watched", PathcompApiDefinitionBody(capabilities=["srv6"]), version=4)
    te.custom_algorithms.update("watched", {"capabilities": ["srv6"]})

    conditional, unconditional = (call.request for call in route.calls)
    assert conditional.headers["If-Match"] == '"4"'
    assert "If-Match" not in unconditional.headers
    assert json.loads(conditional.content) == {"capabilities": ["srv6"]}


@respx.mock
def test_set_enabled_sends_the_state(te: TopologyEngine) -> None:
    route = respx.put(f"{URL}/api/path-computation/custom-algorithms/bare/enabled").respond(
        200, json=fixture("pce/33-custom-enabled.json")["body"]
    )

    te.custom_algorithms.set_enabled("bare", False)

    assert sent(route) == {"enabled": False}


@respx.mock
def test_an_algorithm_without_parameters_reads_none(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/path-computation/custom-algorithms/bare").respond(
        200, json=fixture("pce/29-custom-get-minimal.json")["body"]
    )

    assert te.custom_algorithms.get("bare").parameters is None


@respx.mock
def test_delete(te: TopologyEngine) -> None:
    route = respx.delete(f"{URL}/api/path-computation/custom-algorithms/watched").respond(204)

    te.custom_algorithms.delete("watched")

    assert route.called


@respx.mock
def test_calls_passes_its_filters(te: TopologyEngine) -> None:
    route = respx.get(f"{URL}/api/path-computation/custom-algorithms/watched/calls").respond(
        200, json=fixture("pce/31-custom-calls.json")["body"]
    )

    te.custom_algorithms.calls("watched", status="failed", sort="slowest", limit=10)
    te.custom_algorithms.calls("watched")

    filtered, plain = (call.request.url.params for call in route.calls)
    assert dict(filtered) == {"status": "failed", "sort": "slowest", "limit": "10"}
    assert dict(plain) == {}


@respx.mock
def test_test_sends_the_definition_and_the_request(te: TopologyEngine) -> None:
    definition: dict[str, Any] = {"capabilities": ["sr-mpls"], "atomic-path": {"enabled": True, "source": "x"}}
    run = respx.post(f"{URL}/api/path-computation/custom-algorithms/test").respond(
        200, json=fixture("pce/24-custom-test-run.json")["body"]
    )

    response = te.custom_algorithms.test(definition, {**REQUEST, "custom-algorithm": "test"})

    assert sent(run) == {"definition": definition, "request": {**REQUEST, "custom-algorithm": "test"}}
    assert response.computation == "custom"


# BGP peers and outputs


@respx.mock
def test_bgp_peers(te: TopologyEngine) -> None:
    peer = fixture("topology/bgp-peer.json")
    respx.get(f"{URL}/api/bgp/peers").respond(200, json=[peer])
    create = respx.post(f"{URL}/api/bgp/peers").respond(201, json=peer)
    update = respx.put(f"{URL}/api/bgp/peers/1").respond(200, json=peer)
    delete = respx.delete(f"{URL}/api/bgp/peers/1").respond(204)
    minimal = {"name": "rr1", "peer-address": "192.0.2.1", "user-peer-as": "65000"}

    assert te.bgp_peers.list()[0].peer_address == peer["peer-address"]
    te.bgp_peers.create({**minimal, "auth-password": "s"})
    te.bgp_peers.update(1, {**minimal, "enabled": False})
    te.bgp_peers.delete(1)

    assert sent(create) == {**minimal, "auth-password": "s"}
    assert sent(update) == {**minimal, "enabled": False}
    assert delete.called


@respx.mock
def test_outputs(te: TopologyEngine) -> None:
    output = fixture("topology/output-never-connected.json")
    respx.get(f"{URL}/api/outputs").respond(200, json=[output])
    create = respx.post(f"{URL}/api/outputs").respond(201, json=output)
    update = respx.put(f"{URL}/api/outputs/2").respond(200, json=output)
    delete = respx.delete(f"{URL}/api/outputs/2").respond(204)
    minimal = {"name": "nats", "type": "nats", "connection-url": "nats://bus:4222"}

    assert te.outputs.list()[0].connected_at is None
    te.outputs.create(minimal)
    te.outputs.update(2, {**minimal, "enabled": False})
    te.outputs.delete(2)

    assert sent(create) == minimal
    assert sent(update) == {**minimal, "enabled": False}
    assert delete.called


@respx.mock
def test_a_body_without_a_required_member_is_refused_before_sending(te: TopologyEngine) -> None:
    route = respx.post(f"{URL}/api/bgp/peers").respond(201, json=fixture("topology/bgp-peer.json"))

    with pytest.raises(ValueError, match="'user-peer-as' is required"):
        te.bgp_peers.create({"name": "rr1", "peer-address": "192.0.2.1"})

    assert not route.called
