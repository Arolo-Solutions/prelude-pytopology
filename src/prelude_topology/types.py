"""The objects of the API, generated from the specification of Prelude TE.

Re-exported here so that a client imports them from a public module::

    from prelude_topology.types import PathcompRequest, PathcompResponse

Their names are those of the Go types of Prelude TE, CamelCased with their
package (``pathcomp.Response`` is ``PathcompResponse``, ``topology.NodeExport``
is ``TopologyNodeExport``). Their attributes are snake_case; ``to_dict()`` gives
the JSON back, with its hyphenated keys (``address-family``). The enumerations
are strings: ``answer.computation == "dynamic"`` holds.
"""

from ._generated import models as _models
from ._generated.models import *  # noqa: F403
from ._generated.types import UNSET, Unset

__all__ = [*_models.__all__, "UNSET", "Unset"]
