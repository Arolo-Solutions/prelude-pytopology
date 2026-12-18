from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.request_problem_details import RequestProblemDetails
from ...models.topology_api_topology_stats_response import TopologyApiTopologyStatsResponse
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/topology/stats",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> RequestProblemDetails | TopologyApiTopologyStatsResponse | None:
    if response.status_code == 200:
        response_200 = TopologyApiTopologyStatsResponse.from_dict(response.json())



        return response_200

    if response.status_code == 500:
        response_500 = RequestProblemDetails.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[RequestProblemDetails | TopologyApiTopologyStatsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | TopologyApiTopologyStatsResponse]:
    """ Get topology statistics

     Returns topology statistics including list of domains and per-domain stats

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | TopologyApiTopologyStatsResponse]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | TopologyApiTopologyStatsResponse | None:
    """ Get topology statistics

     Returns topology statistics including list of domains and per-domain stats

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | TopologyApiTopologyStatsResponse
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | TopologyApiTopologyStatsResponse]:
    """ Get topology statistics

     Returns topology statistics including list of domains and per-domain stats

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | TopologyApiTopologyStatsResponse]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | TopologyApiTopologyStatsResponse | None:
    """ Get topology statistics

     Returns topology statistics including list of domains and per-domain stats

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | TopologyApiTopologyStatsResponse
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
