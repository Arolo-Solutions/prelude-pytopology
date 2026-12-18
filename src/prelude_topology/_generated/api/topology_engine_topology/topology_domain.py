from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.request_problem_details import RequestProblemDetails
from ...models.topology_topology_export import TopologyTopologyExport
from typing import cast



def _get_kwargs(
    domain: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/topology/domains/{domain}".format(domain=quote(str(domain), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> RequestProblemDetails | TopologyTopologyExport | None:
    if response.status_code == 200:
        response_200 = TopologyTopologyExport.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = RequestProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 500:
        response_500 = RequestProblemDetails.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[RequestProblemDetails | TopologyTopologyExport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | TopologyTopologyExport]:
    """ Get topology export for specific domain

     Returns the topology export (nodes, links, prefixes) for the specified domain

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | TopologyTopologyExport]
     """


    kwargs = _get_kwargs(
        domain=domain,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | TopologyTopologyExport | None:
    """ Get topology export for specific domain

     Returns the topology export (nodes, links, prefixes) for the specified domain

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | TopologyTopologyExport
     """


    return sync_detailed(
        domain=domain,
client=client,

    ).parsed

async def asyncio_detailed(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | TopologyTopologyExport]:
    """ Get topology export for specific domain

     Returns the topology export (nodes, links, prefixes) for the specified domain

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | TopologyTopologyExport]
     """


    kwargs = _get_kwargs(
        domain=domain,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | TopologyTopologyExport | None:
    """ Get topology export for specific domain

     Returns the topology export (nodes, links, prefixes) for the specified domain

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | TopologyTopologyExport
     """


    return (await asyncio_detailed(
        domain=domain,
client=client,

    )).parsed
