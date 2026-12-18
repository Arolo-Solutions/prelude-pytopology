"""Read-only checks against a running Prelude TE: ``uv run pytest -m lab``.

They need TE_URL and TE_TOKEN (TE_VERIFY=false for a lab certificate) and
write nothing: no path computation either, which adds to the history.
"""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest

from prelude_topology import NotFoundError, TopologyEngine
from prelude_topology.types import Unset

pytestmark = pytest.mark.lab


@pytest.fixture(scope="module")
def lab() -> Iterator[TopologyEngine]:
    url, token = os.environ.get("TE_URL"), os.environ.get("TE_TOKEN")
    if not url or not token:
        pytest.skip("TE_URL and TE_TOKEN are not set")
    client = TopologyEngine(url, token, verify=os.environ.get("TE_VERIFY", "true") != "false")
    yield client
    client.close()


def test_every_list_reads(lab: TopologyEngine) -> None:
    lab.topology.list()
    lab.topology.stats()
    lab.topology.interconnections()
    lab.bgp_peers.list()
    lab.outputs.list()
    lab.custom_algorithms.list()
    lab.path_computation.history()


def test_each_object_reads(lab: TopologyEngine) -> None:
    for domain in lab.topology.stats().domains or []:
        lab.topology.get(domain)
        lab.path_computation.algorithms(domain)
    for peer in lab.bgp_peers.list():
        assert not isinstance(peer.id, Unset)
        assert lab.bgp_peers.get(peer.id).name == peer.name
    for output in lab.outputs.list():
        assert not isinstance(output.id, Unset)
        assert lab.outputs.get(output.id).name == output.name
    for summary in lab.custom_algorithms.list():
        assert not isinstance(summary.name, Unset)
        assert lab.custom_algorithms.get(summary.name).name == summary.name


def test_an_unknown_domain_is_not_found(lab: TopologyEngine) -> None:
    with pytest.raises(NotFoundError):
        lab.topology.get("no-such-domain-999")


def test_health_answers(lab: TopologyEngine) -> None:
    assert lab.health().status in {"ok", "degraded", "down"}


def test_metrics_answer(lab: TopologyEngine) -> None:
    assert "te_" in lab.metrics()
