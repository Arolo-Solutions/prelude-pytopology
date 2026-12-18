from __future__ import annotations

from typing import Any

import httpx
import pytest
import respx

from prelude_topology import (
    ApiError,
    AuthenticationError,
    ConflictError,
    NotFoundError,
    PermissionDenied,
    ServerError,
    TooLargeError,
    TopologyEngine,
    UnprocessableError,
    ValidationError,
)

from .conftest import REQUEST, URL, pce_problem, problem


@respx.mock
@pytest.mark.parametrize(
    ("status", "code", "error_class"),
    [
        (400, "validation_failed", ValidationError),
        (401, "unauthorized", AuthenticationError),
        (403, "forbidden", PermissionDenied),
        (404, "not_found", NotFoundError),
        (409, "conflict", ConflictError),
        (413, "too_large", TooLargeError),
        (422, "no-path", UnprocessableError),
        (500, "internal", ServerError),
        (503, "timeout", ServerError),
        (418, "teapot", ApiError),
    ],
)
def test_each_status_raises_its_error(te: TopologyEngine, status: int, code: str, error_class: type[ApiError]) -> None:
    respx.get(f"{URL}/api/bgp/peers/3").mock(
        return_value=problem(status, code, "the sentence", headers={"X-Request-Id": "req-1"})
    )

    with pytest.raises(error_class) as raised:
        te.bgp_peers.get(3)

    assert type(raised.value) is error_class
    assert raised.value.status == status
    assert raised.value.code == code
    assert raised.value.message == "the sentence"
    assert raised.value.request_id == "req-1"


@respx.mock
def test_no_path_carries_its_code_and_details(te: TopologyEngine) -> None:
    respx.post(f"{URL}/api/path-computation").mock(
        return_value=pce_problem(
            422,
            "no-path",
            "no path from pe1 to pe2 meets the constraints",
            details={"source": "pe1", "destination": "pe2"},
        )
    )

    with pytest.raises(UnprocessableError) as raised:
        te.path_computation.compute(REQUEST)

    assert raised.value.code == "no-path"
    assert raised.value.details == {"source": "pe1", "destination": "pe2"}


@respx.mock
def test_an_invalid_request_comes_back_field_by_field(te: TopologyEngine) -> None:
    respx.post(f"{URL}/api/path-computation").mock(
        return_value=pce_problem(
            400,
            "invalid-request",
            "the request is invalid",
            errors=[
                {"pointer": "#/source/node", "detail": "required"},
                {"pointer": "#/address-family", "detail": "must be ipv4 or ipv6"},
                {"pointer": "#", "detail": "source and destination are the same node"},
            ],
            details={},
        )
    )

    with pytest.raises(ValidationError) as raised:
        te.path_computation.compute(REQUEST)

    assert raised.value.code == "invalid-request"
    assert raised.value.field_errors == {"source": {"node": "required"}, "address-family": "must be ipv4 or ipv6"}
    assert raised.value.non_field_errors == ["source and destination are the same node"]


@respx.mock
def test_a_failed_custom_run_keeps_its_logs_and_warnings(te: TopologyEngine) -> None:
    respx.post(f"{URL}/api/path-computation").mock(
        return_value=pce_problem(
            422,
            "custom-algorithm-error",
            "low-delay failed: division by zero",
            details={"part": "atomic-path", "line": 4},
            **_run_members(),
        )
    )

    with pytest.raises(UnprocessableError) as raised:
        te.path_computation.compute({**REQUEST, "computation": "custom", "custom-algorithm": "low-delay"})

    assert raised.value.code == "custom-algorithm-error"
    assert raised.value.body["custom-algorithm"]["version"] == 3
    assert raised.value.body["logs"] == [{"part": "atomic-path", "message": "start"}]


@respx.mock
def test_a_refused_definition_names_the_faulty_parameter(te: TopologyEngine) -> None:
    respx.post(f"{URL}/api/path-computation/custom-algorithms").mock(
        return_value=pce_problem(
            400,
            "invalid-request",
            "the definition is invalid",
            errors=[
                {
                    "pointer": "#/parameters/1/min",
                    "detail": "greater than max",
                    "parameter": 1,
                    "name": "max-delay",
                    "field": "min",
                },
                {"pointer": "#/atomic-path/source", "detail": "line 3: undefined: foo"},
            ],
            details={"code-errors": [{"part": "atomic-path", "line": 3, "column": 5, "message": "undefined: foo"}]},
        )
    )

    with pytest.raises(ValidationError) as raised:
        te.custom_algorithms.create({"name": "low-delay", "capabilities": ["sr-mpls"]})

    parameter, code = raised.value.problems
    assert (parameter.parameter, parameter.name, parameter.field) == (1, "max-delay", "min")
    assert code.pointer == "#/atomic-path/source"
    assert code.parameter is None
    assert raised.value.details["code-errors"][0]["line"] == 3


@respx.mock
def test_the_code_member_is_read_when_the_type_says_nothing(te: TopologyEngine) -> None:
    respx.post(f"{URL}/api/path-computation").respond(
        422,
        json={"type": "about:blank", "status": 422, "detail": "no path", "code": "no-path"},
        headers={"Content-Type": "application/problem+json"},
    )

    with pytest.raises(UnprocessableError) as raised:
        te.path_computation.compute(REQUEST)

    assert raised.value.code == "no-path"


@respx.mock
def test_a_problem_without_detail_shows_its_title(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/bgp/peers/3").respond(
        404,
        json={"type": "urn:gweb:problem:not_found", "title": "Not Found", "status": 404},
        headers={"Content-Type": "application/problem+json"},
    )

    with pytest.raises(NotFoundError) as raised:
        te.bgp_peers.get(3)

    assert raised.value.message == "Not Found"


@respx.mock
def test_a_body_that_is_not_json_still_raises(te: TopologyEngine) -> None:
    respx.get(f"{URL}/api/topology").mock(return_value=httpx.Response(502, text="Bad Gateway"))

    with pytest.raises(ServerError) as raised:
        te.topology.list()

    assert raised.value.status == 502
    assert raised.value.message == "Bad Gateway"
    assert raised.value.code == ""


# A status the route declares (404 on GET /api/bgp/peers/{id}, 400 on a
# compute) is parsed by the generated client: a body that is not the declared
# JSON must still raise the error of its status, not a decoding error.
@respx.mock
@pytest.mark.parametrize(
    ("body", "content_type"),
    [(b"<html>proxy</html>", "text/html"), (b"", "application/json"), (b"[1, 2]", "application/json")],
)
def test_a_declared_status_with_another_body_still_raises(te: TopologyEngine, body: bytes, content_type: str) -> None:
    respx.get(f"{URL}/api/bgp/peers/3").respond(404, content=body, headers={"Content-Type": content_type})
    respx.post(f"{URL}/api/path-computation").respond(400, content=body, headers={"Content-Type": content_type})
    respx.delete(f"{URL}/api/outputs/3").respond(404, content=body, headers={"Content-Type": content_type})

    with pytest.raises(NotFoundError):
        te.bgp_peers.get(3)
    with pytest.raises(ValidationError):
        te.path_computation.compute(REQUEST)
    with pytest.raises(NotFoundError):
        te.outputs.delete(3)


@respx.mock
def test_a_pointer_is_decoded_key_by_key(te: TopologyEngine) -> None:
    respx.post(f"{URL}/api/path-computation").mock(
        return_value=problem(
            400,
            "invalid-request",
            "invalid",
            errors=[{"pointer": "#/parameters/max~1delay", "detail": "not an integer"}],
        )
    )

    with pytest.raises(ValidationError) as raised:
        te.path_computation.compute(REQUEST)

    assert raised.value.field_errors == {"parameters": {"max/delay": "not an integer"}}


@respx.mock
@pytest.mark.parametrize("errors", [None, "garbage", [1, "x", None], [{"detail": "no pointer"}]])
def test_malformed_errors_still_raise_the_error_of_the_status(te: TopologyEngine, errors: object) -> None:
    respx.post(f"{URL}/api/path-computation").respond(
        400,
        json={"type": "urn:gweb:problem:invalid-request", "status": 400, "detail": "bad", "errors": errors},
        headers={"Content-Type": "application/problem+json"},
    )

    with pytest.raises(ValidationError) as raised:
        te.path_computation.compute(REQUEST)

    assert raised.value.message == "bad"


def _run_members() -> dict[str, Any]:
    """The members a failed custom computation adds to its problem."""
    return {
        "custom-algorithm": {"name": "low-delay", "version": 3, "steps": 120},
        "logs": [{"part": "atomic-path", "message": "start"}],
        "warnings": [],
    }
