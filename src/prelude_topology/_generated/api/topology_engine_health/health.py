from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.metrics_web_health_response import MetricsWebHealthResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    verbose: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["verbose"] = verbose


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/health",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MetricsWebHealthResponse | None:
    if response.status_code == 200:
        response_200 = MetricsWebHealthResponse.from_dict(response.json())



        return response_200

    if response.status_code == 503:
        response_503 = MetricsWebHealthResponse.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MetricsWebHealthResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    verbose: bool | Unset = UNSET,

) -> Response[MetricsWebHealthResponse]:
    """ Health snapshot (JSON)

     Returns a JSON snapshot of Prelude TE service health, including per-subsystem checks (database, BGP,
    topology, outputs, licensing). Public endpoint. Responds with HTTP 200 when status is "ok" or
    "degraded", and HTTP 503 when status is "down". Pass ?verbose=false to get a trimmed payload
    (status, service, uptime, timestamp only) — useful for K8s liveness probes.

    Args:
        verbose (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MetricsWebHealthResponse]
     """


    kwargs = _get_kwargs(
        verbose=verbose,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    verbose: bool | Unset = UNSET,

) -> MetricsWebHealthResponse | None:
    """ Health snapshot (JSON)

     Returns a JSON snapshot of Prelude TE service health, including per-subsystem checks (database, BGP,
    topology, outputs, licensing). Public endpoint. Responds with HTTP 200 when status is "ok" or
    "degraded", and HTTP 503 when status is "down". Pass ?verbose=false to get a trimmed payload
    (status, service, uptime, timestamp only) — useful for K8s liveness probes.

    Args:
        verbose (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MetricsWebHealthResponse
     """


    return sync_detailed(
        client=client,
verbose=verbose,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    verbose: bool | Unset = UNSET,

) -> Response[MetricsWebHealthResponse]:
    """ Health snapshot (JSON)

     Returns a JSON snapshot of Prelude TE service health, including per-subsystem checks (database, BGP,
    topology, outputs, licensing). Public endpoint. Responds with HTTP 200 when status is "ok" or
    "degraded", and HTTP 503 when status is "down". Pass ?verbose=false to get a trimmed payload
    (status, service, uptime, timestamp only) — useful for K8s liveness probes.

    Args:
        verbose (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MetricsWebHealthResponse]
     """


    kwargs = _get_kwargs(
        verbose=verbose,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    verbose: bool | Unset = UNSET,

) -> MetricsWebHealthResponse | None:
    """ Health snapshot (JSON)

     Returns a JSON snapshot of Prelude TE service health, including per-subsystem checks (database, BGP,
    topology, outputs, licensing). Public endpoint. Responds with HTTP 200 when status is "ok" or
    "degraded", and HTTP 503 when status is "down". Pass ?verbose=false to get a trimmed payload
    (status, service, uptime, timestamp only) — useful for K8s liveness probes.

    Args:
        verbose (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MetricsWebHealthResponse
     """


    return (await asyncio_detailed(
        client=client,
verbose=verbose,

    )).parsed
