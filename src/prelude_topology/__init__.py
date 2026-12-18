"""Python client for the Prelude TE API.

::

    from prelude_topology import TopologyEngine, UnprocessableError

    with TopologyEngine("https://te.example.com", token="...") as te:
        try:
            answer = te.path_computation.compute(
                {"domain": "core", "source": {"node": "pe1"}, "destination": {"node": "pe2"}}
            )
        except UnprocessableError as refused:
            print(refused.code, refused.message)      # no-path, ...
"""

from importlib.metadata import version as _version

from .client import TopologyEngine
from .errors import (
    ApiError,
    AuthenticationError,
    ConflictError,
    ConnectionRefused,
    NameNotResolved,
    NotFoundError,
    PermissionDenied,
    PreludeError,
    Problem,
    RequestTimeout,
    ServerError,
    TLSFailed,
    TLSUntrusted,
    TooLargeError,
    UnprocessableError,
    Unreachable,
    ValidationError,
)

__version__ = _version("prelude-pytopology")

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
    "TopologyEngine",
    "UnprocessableError",
    "Unreachable",
    "ValidationError",
    "__version__",
]
