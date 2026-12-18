"""The messages of a NATS output, built from the exports recorded from Prelude TE."""

from __future__ import annotations

import json
from typing import Any

import pytest

from prelude_topology import PreludeError
from prelude_topology.messages import MessageError, OutputMessage, decode_message, subject
from prelude_topology.types import TopologyLinkExport, TopologyNodeExport, TopologyPrefixExport

from .conftest import fixture

DOMAIN = fixture("topology/topology-domain.json")
NODE: dict[str, Any] = fixture("topology/node.json")
LINK: dict[str, Any] = fixture("topology/link.json")
PREFIX: dict[str, Any] = DOMAIN["prefixes"][0]


def message(kind: str, data: Any, action: str = "update", domain: Any = "100") -> dict[str, Any]:
    return {"domain": domain, "type": kind, "action": action, "data": data}


@pytest.mark.parametrize(
    ("kind", "data", "export"),
    [("node", NODE, TopologyNodeExport), ("link", LINK, TopologyLinkExport), ("prefix", PREFIX, TopologyPrefixExport)],
)
def test_each_type_gives_its_export(kind: str, data: dict[str, Any], export: type) -> None:
    change = decode_message(json.dumps(message(kind, data)).encode())

    assert change == OutputMessage("100", kind, "update", change.data)  # type: ignore[arg-type]
    assert isinstance(change.data, export)
    assert change.data.to_dict() == data


def test_bytes_text_and_mapping_read_alike() -> None:
    body = message("link", LINK, "withdraw")

    assert decode_message(json.dumps(body)) == decode_message(json.dumps(body).encode()) == decode_message(body)
    assert decode_message(body).action == "withdraw"


@pytest.mark.parametrize("kind", ["Link", "LINK", "Node"])
def test_type_is_read_in_either_case(kind: str) -> None:
    data = LINK if kind.lower() == "link" else NODE

    assert decode_message(message(kind, data)).type == kind.lower()


@pytest.mark.parametrize(
    ("payload", "says"),
    [
        (b"\xff", "not JSON"),
        ("{", "not JSON"),
        ("[]", "not a JSON object"),
        (message("link", LINK, domain=None), "domain"),
        (message("link", LINK, domain=100), "domain"),
        (message("interconnection", {}), "type"),
        (message(None, LINK), "type"),  # type: ignore[arg-type]
        (message("link", LINK, action="delete"), "action"),
        (message("link", None), "data"),
        (message("link", {"key": "x"}), "not a link export"),
        (message("node", LINK), "not a node export"),
    ],
)
def test_anything_else_is_a_message_error(payload: Any, says: str) -> None:
    with pytest.raises(MessageError, match=says) as raised:
        decode_message(payload)

    assert isinstance(raised.value, PreludeError) and isinstance(raised.value, ValueError)


def test_subjects() -> None:
    assert subject("100") == "prelude.te.topology.100"
    assert subject() == "prelude.te.topology.>"
