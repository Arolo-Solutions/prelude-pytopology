from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import httpx
import pytest

from prelude_topology import TopologyEngine

URL = "https://te.example.com"


@pytest.fixture
def te() -> Iterator[TopologyEngine]:
    client = TopologyEngine(URL, token="test-token")
    yield client
    client.close()


def problem(
    status: int,
    kind: str,
    detail: str,
    errors: list[dict[str, Any]] | None = None,
    headers: dict[str, str] | None = None,
    **members: Any,
) -> httpx.Response:
    """A refusal as every Prelude API answers it: an RFC 9457 problem, with the
    members of a path computation problem (``code``, ``details``...) when given."""
    body: dict[str, Any] = {
        "type": f"urn:gweb:problem:{kind}",
        "title": "the title",
        "status": status,
        "detail": detail,
        "instance": "/api/somewhere",
        **members,
    }
    if errors is not None:
        body["errors"] = errors
    return httpx.Response(
        status,
        content=json.dumps(body).encode(),
        headers={"Content-Type": "application/problem+json", **(headers or {})},
    )


REQUEST: dict[str, Any] = {
    "domain": "core",
    "address-family": "ipv4",
    "computation": "dynamic",
    "dataplane": "sr-mpls",
    "source": {"node": "pe1"},
    "destination": {"node": "pe2"},
}


FIXTURES = Path(__file__).parent / "fixtures"


def fixture(name: str) -> Any:
    """A response recorded from Prelude TE, as its handler encodes it: ``topology/<name>`` is
    the body alone, ``pce/<name>`` the method, path, status and body of the exchange."""
    return json.loads((FIXTURES / name).read_text())


def answer() -> dict[str, Any]:
    """A path computation answer, as POST /api/path-computation gives it (SR-MPLS, dynamic)."""
    body: dict[str, Any] = fixture("pce/03-srmpls.json")["body"]
    return body


def algorithm() -> dict[str, Any]:
    """A custom algorithm, as GET /api/path-computation/custom-algorithms/{name} gives it."""
    body: dict[str, Any] = fixture("pce/28-custom-get.json")["body"]
    return body


def pce_problem(
    status: int,
    code: str,
    detail: str,
    details: dict[str, Any] | None = None,
    errors: list[dict[str, Any]] | None = None,
    **members: Any,
) -> httpx.Response:
    """A refusal of the path computation: the problem with its PCE members, ``code``
    (as in its type) and ``details``, and the others given (``logs``...)."""
    return problem(status, code, detail, errors, code=code, details=details or {}, **members)
