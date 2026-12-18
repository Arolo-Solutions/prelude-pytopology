"""The errors the client raises.

Every Prelude API answers a refusal with one body, an RFC 9457 problem
(``application/problem+json``): ``type`` (``urn:gweb:problem:<code>``),
``title``, ``status``, ``detail``, and on an invalid input ``errors``, each with
the JSON Pointer of the key it is on (``#`` for the body as a whole) and its
detail. :func:`raise_for` reads it into one of the exceptions below, chosen on
the HTTP status. Decide on the class or on :attr:`ApiError.code`, never on the
message, which is written for a person.

The problems of the path computation (``/api/path-computation``) carry more:
``code`` (``no-path``, ``unknown-domain``...), ``details``, and for a custom
algorithm its ``logs``, ``warnings`` and ``custom-algorithm`` run. They are on
:attr:`ApiError.details` and :attr:`ApiError.body`.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from http import HTTPStatus
from typing import Any, NoReturn
from urllib.parse import unquote

__all__ = [
    "ApiError",
    "AuthenticationError",
    "ConflictError",
    "ConnectionRefused",
    "NameNotResolved",
    "NotFoundError",
    "PermissionDenied",
    "PreludeError",
    "Problem",
    "RequestTimeout",
    "ServerError",
    "TLSFailed",
    "TLSUntrusted",
    "TooLargeError",
    "UnprocessableError",
    "Unreachable",
    "ValidationError",
    "raise_for",
]


class PreludeError(Exception):
    """Base of every error this client raises."""


class Unreachable(PreludeError):
    """No answer could be had: the connection failed.

    A subclass says why when the network layer does (:class:`ConnectionRefused`,
    :class:`NameNotResolved`, :class:`TLSUntrusted`, :class:`TLSFailed`); this class
    itself is a connection reset or a broken exchange.
    """

    def __init__(self, url: str, reason: str) -> None:
        super().__init__(f"{url} unreachable: {reason}")
        self.url = url
        """The URL of the request."""
        self.reason = reason
        """What the network layer said, for a log or a detail line, not for a decision."""


class ConnectionRefused(Unreachable):
    """Nothing listens on the host and port of the URL: the server is stopped, or the
    port is wrong."""


class NameNotResolved(Unreachable):
    """The host name of the URL does not resolve: a typo, a missing hosts entry, or a
    VPN that is down."""


class TLSFailed(Unreachable):
    """The TLS handshake failed for another reason than the certificate (a protocol or
    cipher mismatch, plain HTTP on the port)."""


class TLSUntrusted(TLSFailed):
    """The server answered with a certificate this client does not trust: give the
    client the CA that signed it, or the host name in the URL does not match it."""


class RequestTimeout(PreludeError):
    """The server did not answer within the client's timeout.

    :attr:`phase` says where it ran out: ``"connect"`` (the host did not take the
    connection: down, or a firewall drops it), ``"read"`` (connected, no answer: the
    server is busy or frozen), ``"write"`` or ``"pool"``.
    """

    def __init__(self, url: str, timeout: float | None, phase: str = "read") -> None:
        after = f" after {timeout:g}s" if timeout is not None else ""
        what = "took no connection" if phase == "connect" else "did not answer"
        super().__init__(f"{url} {what}{after}")
        self.url = url
        """The URL of the request."""
        self.timeout = timeout
        """The timeout that ran out, in seconds."""
        self.phase = phase
        """Where the timeout ran out: connect, read, write or pool."""


@dataclass(frozen=True)
class Problem:
    """One error of a refused input: the JSON Pointer of the key of the body it
    is on (``#/name``, ``#`` for the body as a whole) and its detail.

    A refused custom algorithm says more of a faulty parameter: its index in
    ``parameters`` (:attr:`parameter`), its :attr:`name` and the faulty
    :attr:`field`, the row of the editor. An error of a code part is on
    ``#/<part>/source``, its detail starting with ``line <n>:``."""

    pointer: str
    detail: str
    parameter: int | None = None
    """The index of the faulty parameter of a custom algorithm."""
    name: str | None = None
    """The name of the faulty parameter of a custom algorithm."""
    field: str | None = None
    """The faulty field of that parameter."""


class ApiError(PreludeError):
    """A refusal or a failure answered by the API."""

    def __init__(
        self,
        status: int,
        code: str,
        message: str,
        *,
        field_errors: Mapping[str, Any] | None = None,
        non_field_errors: list[str] | None = None,
        problems: list[Problem] | None = None,
        details: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        request_id: str | None = None,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(f"{status} {code}: {message}")
        self.status = status
        """The HTTP status."""
        self.code = code
        """The stable category: ``validation_failed``, ``not_found``, ``conflict``, and the codes
        of the path computation: ``no-path``, ``unknown-domain``, ``invalid-request``..."""
        self.message = message
        """The sentence for a person, to show as it is."""
        self.field_errors: Mapping[str, Any] = field_errors or {}
        """The first error of each key of a refused body, keyed by the JSON name sent, nested like the body sent."""
        self.non_field_errors: list[str] = non_field_errors or []
        """The errors on the body as a whole (``#``): what a refused form breaks that belongs to no
        single field."""
        self.problems: list[Problem] = problems or []
        """Every error of the body, in order, each on its JSON Pointer."""
        self.details: Mapping[str, Any] = details or {}
        """The ``details`` of a path computation problem: what the code is about (the domain, the
        endpoint, the waypoint...), ``code-errors`` for a refused custom algorithm. Empty elsewhere."""
        self.body: Mapping[str, Any] = body or {}
        """The problem as answered, every member included: the ``logs``, ``warnings`` and
        ``custom-algorithm`` of a failed custom computation are read here."""
        self.request_id = request_id
        """The id of the request (``X-Request-Id``), to find it in the server's log."""
        self.retry_after = retry_after
        """Seconds to wait before calling again (``Retry-After``), on a 429 or a 503; ``None`` if not said."""


class ValidationError(ApiError):
    """400: the input breaks a rule (``validation_failed``, ``invalid-request``, ``invalid-parameter``,
    ``capability-not-supported``) or cannot be read (``bad_request``)."""


class AuthenticationError(ApiError):
    """401: no token, or a token the API refuses."""


class PermissionDenied(ApiError):
    """403: the token's user may not do this."""


class NotFoundError(ApiError):
    """404: the object does not exist."""


class ConflictError(ApiError):
    """409: a state guard refuses the action: a custom algorithm changed since the version
    given to an update, or a database held by concurrent saves (retry)."""


class TooLargeError(ApiError):
    """413: the body sent is over its limit."""


class UnprocessableError(ApiError):
    """422: a valid request with no answer: ``no-path``, ``unknown-domain``,
    ``endpoint-not-found``, ``custom-algorithm-error``... :attr:`~ApiError.code` says which,
    :attr:`~ApiError.details` what about."""


class ServerError(ApiError):
    """5xx: a failure of the server; the message says nothing more, the request id finds it in the log.

    A path computation past the ``request-timeout`` of the TE is a 503 whose code is ``timeout``."""


_BY_STATUS: dict[int, type[ApiError]] = {
    400: ValidationError,
    401: AuthenticationError,
    403: PermissionDenied,
    404: NotFoundError,
    409: ConflictError,
    413: TooLargeError,
    422: UnprocessableError,
}


def raise_for(status: int, content: bytes, headers: Mapping[str, str]) -> NoReturn:
    """Raise the error an API answer stands for. The same function reads the
    refusals of every Prelude API."""
    body: dict[str, Any] = {}
    try:
        decoded = json.loads(content)
        if isinstance(decoded, dict):
            body = decoded
    except ValueError:
        pass

    error_class = _BY_STATUS.get(status, ServerError if status >= 500 else ApiError)
    message = body.get("detail") or body.get("title") or content.decode(errors="replace").strip() or _phrase(status)
    errors = body.get("errors")
    problems = [
        Problem(
            pointer=str(error.get("pointer") or "#"),
            detail=str(error.get("detail") or ""),
            parameter=error["parameter"] if isinstance(error.get("parameter"), int) else None,
            name=error["name"] if isinstance(error.get("name"), str) else None,
            field=error["field"] if isinstance(error.get("field"), str) else None,
        )
        for error in (errors if isinstance(errors, list) else [])
        if isinstance(error, dict)
    ]
    details = body.get("details")
    field_errors: dict[str, Any] = {}
    for problem in problems:
        if problem.pointer != "#":
            _set_first(field_errors, _keys(problem.pointer), problem.detail)
    raise error_class(
        status,
        _code(body.get("type")) or _str(body.get("code")),
        message,
        field_errors=field_errors,
        non_field_errors=[problem.detail for problem in problems if problem.pointer == "#"],
        problems=problems,
        details=details if isinstance(details, dict) else None,
        body=body,
        request_id=headers.get("X-Request-Id"),
        retry_after=_seconds(headers.get("Retry-After")),
    )


def _code(problem_type: Any) -> str:
    """The stable code of a problem: what its ``type`` says after the last ``:``
    or ``/`` (``urn:gweb:problem:conflict`` and ``https://.../problems/conflict``
    are ``conflict``, ``urn:gweb:problem:no-path`` is ``no-path``, the ``code`` of
    the path computation problems). ``about:blank``, the type of a problem that says no more
    than its status, has none, like a body that is not a problem."""
    if not isinstance(problem_type, str) or problem_type == "about:blank":
        return ""
    return re.split(r"[:/]", problem_type)[-1]


def _keys(pointer: str) -> list[str]:
    """The keys a JSON Pointer goes through: ``#/devices/0/name`` is
    ``["devices", "0", "name"]``. A pointer in a URI fragment is percent-encoded
    (RFC 6901 section 6): each key is decoded, then ``~1`` is ``/`` and ``~0`` is ``~``."""
    path = pointer.removeprefix("#").removeprefix("/")
    return [unquote(key).replace("~1", "/").replace("~0", "~") for key in path.split("/")]


def _set_first(tree: dict[str, Any], keys: list[str], detail: str) -> None:
    """Put a detail under its keys, nested, unless the place already holds one."""
    for key in keys[:-1]:
        child = tree.setdefault(key, {})
        if not isinstance(child, dict):
            return
        tree = child
    tree.setdefault(keys[-1], detail)


def _seconds(value: str | None) -> int | None:
    """A ``Retry-After`` given in seconds; an HTTP date or garbage reads as not said."""
    if value is None or not value.strip().isdigit():
        return None
    return int(value)


def _phrase(status: int) -> str:
    try:
        return HTTPStatus(status).phrase
    except ValueError:
        return f"HTTP {status}"


def _str(value: Any) -> str:
    return value if isinstance(value, str) else ""
