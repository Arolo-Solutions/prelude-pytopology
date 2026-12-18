# prelude-pytopology

Python client for the [Prelude TE](https://www.arolo-solutions.com/) API.

Prelude TE learns the topology of the network through BGP-LS, one per IGP domain, and computes paths on it (PCE):
a dynamic computation under constraints, the resolution of an explicit segment list, or a custom algorithm whose code
the TE runs. It publishes the topology to outputs (NATS).

This package lets an application read the topology, compute paths, manage the custom algorithms, the BGP-LS peers and
the outputs.

```python
from prelude_topology import TopologyEngine, UnprocessableError

with TopologyEngine("https://te.example.com", token="...") as te:
    for domain in te.topology.stats().domains:
        print(domain, te.path_computation.algorithms(domain).to_dict())

    try:
        answer = te.path_computation.compute({
            "domain": "core",
            "address-family": "ipv4",
            "computation": "dynamic",
            "dataplane": "sr-mpls",
            "source": {"node": "pe1"},
            "destination": {"node": "pe2"},
            "constraints": {"max-cost": {"delay": 20000}},
        })
        print([hop.name for hop in answer.atomic_path.hops], answer.cost.igp)
    except UnprocessableError as refused:      # a valid request with no answer
        print(refused.code, refused.message)   # "no-path", "endpoint-not-found"...
```

A body is given as a dictionary keyed by the JSON names of the API, hyphens included (`"address-family"`), or as the
generated object (`PathcompRequest`...). A dictionary is read with the object's `from_dict`: a key the specification
does not know is sent as it is.

## Install

Python 3.11 or later.

```sh
uv add "prelude-pytopology @ git+https://github.com/Arolo-Solutions/prelude-pytopology@v1.0.0"
```

## What it covers

| | |
|---|---|
| `te.topology` | `list` (every domain), `get(domain)`, `node(domain, node)`, `link(domain, link)`, `stats`, `interconnections` |
| `te.path_computation` | `compute`, `algorithms(domain)`, `history`, `add_history`, `clear_history` |
| `te.custom_algorithms` | `list` (the enabled ones), `get`, `create`, `update` (conditional with `version=`), `set_enabled`, `delete`, `calls`, `check`, `test` |
| `te.bgp_peers` | `list`, `get`, `create`, `update`, `delete` |
| `te.outputs` | `list`, `get`, `create`, `update`, `delete` |
| `te.health()`, `te.metrics()` | the health snapshot (the 503 of a `down` included), the Prometheus metrics |
| `prelude_topology.messages` | `decode_message`: one message of a NATS output of the TE, typed (no connection: bring your NATS client) |

Methods return the objects of the API, importable from `prelude_topology.types`. Their names are those of the Go types
of Prelude TE, CamelCased with their package: `pathcomp.Response` is `PathcompResponse`, `topology.NodeExport` is
`TopologyNodeExport`. Their attributes are snake_case (`answer.atomic_path`), `to_dict()` gives the JSON back.
Enumerations are strings: `answer.computation == "dynamic"` holds.

A member the TE always writes is a plain attribute (`answer.computation`, `node.name`); one it may leave out is typed
`X | Unset`, one it may write as `null` is `X | None` (`output.connected_at`, `history_entry.code`). A body given as a
dictionary without a member the API requires raises `ValueError` naming it, before anything is sent.

`bgp_peers.update` and `outputs.update` replace the whole configuration: a member left out is reset, not kept.

## NATS output messages

The TE publishes every change of a domain's topology to its NATS outputs, on `prelude.te.topology.<domain>`. The
package does not connect to NATS; it reads what your NATS client receives:

```python
from prelude_topology.messages import MessageError, decode_message, subject

await nc.subscribe(subject(), cb=on_message)          # "prelude.te.topology.>": every domain

async def on_message(msg):
    try:
        change = decode_message(msg.data)               # bytes, text or the decoded JSON
    except MessageError as unreadable:                 # a message is untrusted input
        log.warning("skipped: %s", unreadable)
        return
    print(change.domain, change.type, change.action)   # "100", "link", "withdraw"
    print(change.data.key)                             # TopologyLinkExport, as the REST export
```

`type` is `node`, `link` or `prefix`, always lower case (the TE writes `Link` or `link`); `action` is `update` or
`withdraw`; `data` is the typed export of the entity, the same object as `te.topology` returns, also for a withdraw.
`decode_message` raises `MessageError` (a `PreludeError` and a `ValueError`) for anything else, never another exception.

## Errors

A refusal raises an exception chosen on the HTTP status. Decide on the class or on `error.code`; show
`error.message` as it is, it is written for a person.

| Exception | Status | When |
|---|---|---|
| `ValidationError` | 400 | the input breaks a rule (`invalid-request`, `invalid-parameter`, `capability-not-supported`): `problems` says where |
| `AuthenticationError` | 401 | no token, or a token the TE refuses |
| `PermissionDenied` | 403 | the token's user may not do this |
| `NotFoundError` | 404 | the object does not exist (a domain, a node, a custom algorithm...) |
| `ConflictError` | 409 | a custom algorithm changed since the `version` given to `update`, or concurrent saves (retry) |
| `TooLargeError` | 413 | the body is over its limit (1 MiB for a computation) |
| `UnprocessableError` | 422 | a valid request with no answer: `no-path`, `unknown-domain`, `custom-algorithm-error`... |
| `ServerError` | 5xx | a failure of the server; `request_id` finds it in its log. A computation past the TE's `request-timeout` is a 503 whose code is `timeout` |

All derive from `ApiError`, itself a `PreludeError`. The TE answers a refusal with an RFC 9457 problem
(`application/problem+json`): `error.code` is the end of its `type` (`urn:gweb:problem:no-path` is `no-path`),
`error.message` its `detail`. The problems of the path computation carry more: `error.details` says what the code is
about, and `error.body` holds the whole problem, the `logs`, `warnings` and `custom-algorithm` run of a failed custom
computation included.

Each error of an invalid input comes back as a `Problem`: the JSON Pointer of the key it is on (`#/source/node`, `#`
for the body as a whole) and its detail. A refused custom algorithm also names the faulty parameter (`parameter`, its
index, `name` and `field`); the errors of its code are on `#/<part>/source` and in `error.details["code-errors"]`.

```python
try:
    te.custom_algorithms.create(definition)
except ValidationError as invalid:
    for problem in invalid.problems:
        print(problem.pointer, problem.detail)
```

A timeout raises `RequestTimeout` and a failed connection `Unreachable` (`ConnectionRefused`, `NameNotResolved`,
`TLSUntrusted`, `TLSFailed`): a caller never imports httpx.

## Development

The client in `src/prelude_topology/_generated/` is generated by
[openapi-python-client](https://github.com/openapi-generators/openapi-python-client) from `spec/openapi.json`, the
specification of a Prelude TE version, converted from the Swagger 2 that swag writes. Both are committed, and the
client is never edited by hand: a defect of the generated client is fixed in the specification, so report it in an
[issue](https://github.com/Arolo-Solutions/prelude-pytopology/issues).

The specification is written from the sources of Prelude TE, which are not public; everything else works from the
committed `spec/openapi.json`.

```sh
uv run pytest -m "not lab"                                  # unit tests
uv run ruff check . && uv run ruff format --check .         # lint
uv run mypy                                                 # mypy --strict
TE_URL=... TE_TOKEN=... uv run pytest -m lab                # read-only, against a running Prelude TE

# regenerate the client: git diff then shows what changed
uv run openapi-python-client generate --path spec/openapi.json --meta none --overwrite \
    --output-path src/prelude_topology/_generated --config openapi-python-client.yml
```

The tests replay responses recorded from a Prelude TE lab (`tests/fixtures/`): in the repository published on
GitHub, their IPv4 addresses and AS numbers are moved to the documentation ranges.

The hand-written layer is `client.py`, `resources.py`, `errors.py`, `types.py` and `messages.py` (the NATS messages are
not in the REST specification).

## Versions

The versions of this package do not follow those of Prelude TE: the CHANGELOG names the version of Prelude TE each
one is for. `1.0.x` is for Prelude TE `1.1`.

## License

Apache License 2.0, see [LICENSE](LICENSE). Copyright 2026 Arolo Solutions.
