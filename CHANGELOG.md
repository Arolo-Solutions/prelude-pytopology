# Changelog

## 1.0.0 (2026-12-18)

The first release of the Python client for Prelude TE: everything the TE's API offers, from a Python application.

### What you can do

- **Explore the topology** that Prelude TE learns from the network: the domains, their nodes and links, statistics, and
  the interconnections between domains.
- **Compute paths** on that topology: the best path under constraints (maximum cost or delay, bandwidth, link colours,
  nodes or links to avoid...), or an explicit list of segments, over IP, SR-MPLS or SRv6. Keep a history of the
  computations.
- **Bring your own algorithms**: create, check, test and enable custom path computation algorithms. An update can be
  made conditional, so that two people editing the same algorithm do not overwrite each other's changes.
- **Configure Prelude TE**: its BGP-LS peers and its NATS outputs.
- **Follow the network live**: decode the topology changes Prelude TE publishes on NATS, with the NATS client of your
  choice.
- **Watch the service**: its health and its Prometheus metrics.

### Simple to use

- One entry point: `TopologyEngine(url, token)`.
- Send requests as plain dictionaries, written as in the API's JSON, or as typed objects.
- Get typed answers back: your editor completes them and mypy checks them.
- Clear errors: one exception per kind of problem (`NotFoundError`, `ValidationError`, `UnprocessableError` when no
  path exists...), with a message written for people and the field at fault. A timeout or an unreachable server has
  its own exception too.

### Requirements

Python 3.11 or later, and Prelude TE 1.1. See the [README](README.md) to install and get started.
