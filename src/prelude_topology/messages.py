"""The messages of a NATS output of Prelude TE.

Prelude TE publishes every change of a domain's topology to its outputs, on the subject
``prelude.te.topology.<domain>``, as one JSON message (``topology.OutputMessage``)::

    {"domain": "100", "type": "link", "action": "update", "data": {...}}

``type`` is ``node``, ``link`` or ``prefix``; ``action`` is ``update`` or ``withdraw``; ``data``
is the export of the entity, the same object as the REST API's (``topology.NodeExport``,
``LinkExport``, ``PrefixExport``), also for a withdraw. Prelude TE writes ``type`` in either
case (``Link`` for a change, ``node`` for the parent node of a changed prefix): it is read
case-insensitively.

::

    from prelude_topology.messages import decode_message

    async def on_message(msg):
        change = decode_message(msg.data)
        if change.type == "link" and change.action == "withdraw":
            print(change.data.key)

A message is untrusted input: :func:`decode_message` raises :class:`MessageError` for anything
that is not such a message, never another exception.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Literal, cast

from .errors import PreludeError
from .types import TopologyLinkExport, TopologyNodeExport, TopologyPrefixExport

__all__ = ["SUBJECT_PREFIX", "MessageError", "OutputMessage", "decode_message", "subject"]

SUBJECT_PREFIX = "prelude.te.topology"

Kind = Literal["node", "link", "prefix"]
Action = Literal["update", "withdraw"]
Export = TopologyNodeExport | TopologyLinkExport | TopologyPrefixExport

_EXPORTS: dict[str, type[TopologyNodeExport] | type[TopologyLinkExport] | type[TopologyPrefixExport]] = {
    "node": TopologyNodeExport,
    "link": TopologyLinkExport,
    "prefix": TopologyPrefixExport,
}
_ACTIONS = ("update", "withdraw")


class MessageError(PreludeError, ValueError):
    """A message that is not a message of a Prelude TE output: not JSON, a member missing or of
    the wrong type, an unknown ``type`` or ``action``, or ``data`` that is not the export of its
    type. The message says which."""


@dataclass(frozen=True)
class OutputMessage:
    """One change of the topology: ``type`` is always lower case, ``data`` the typed export
    (``data.to_dict()`` gives the JSON back)."""

    domain: str
    type: Kind
    action: Action
    data: Export


def subject(domain: str | None = None) -> str:
    """The subject of a domain's messages, or the wildcard of every domain (``domain=None``)."""
    return f"{SUBJECT_PREFIX}.{domain if domain is not None else '>'}"


def decode_message(payload: bytes | str | Mapping[str, Any]) -> OutputMessage:
    """The message of ``payload``: the raw bytes of a NATS message, its text, or the JSON
    already decoded. Raises :class:`MessageError` when it cannot be read."""
    try:
        message = json.loads(payload) if isinstance(payload, bytes | str) else payload
    except (ValueError, UnicodeDecodeError) as exc:
        raise MessageError(f"not JSON: {exc}") from exc
    if not isinstance(message, Mapping):
        raise MessageError("not a JSON object")
    domain, kind, action, data = (message.get(k) for k in ("domain", "type", "action", "data"))
    if not isinstance(domain, str) or not domain:
        raise MessageError("domain: missing or not a string")
    if not isinstance(kind, str) or kind.lower() not in _EXPORTS:
        raise MessageError(f"type: {kind!r} is not node, link or prefix")
    if action not in _ACTIONS:
        raise MessageError(f"action: {action!r} is not update or withdraw")
    if not isinstance(data, Mapping):
        raise MessageError("data: missing or not an object")
    kind = kind.lower()
    try:
        export = _EXPORTS[kind].from_dict(dict(data))
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise MessageError(f"data: not a {kind} export ({exc!r})") from exc
    return OutputMessage(domain, cast(Kind, kind), cast(Action, action), export)
