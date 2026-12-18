from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.request_problem_details import RequestProblemDetails
from ...models.topology_node_export import TopologyNodeExport
from typing import cast



def _get_kwargs(
    domain: str,
    node: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/topology/domains/{domain}/nodes/{node}".format(domain=quote(str(domain), safe=""),node=quote(str(node), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> RequestProblemDetails | TopologyNodeExport | None:
    if response.status_code == 200:
        response_200 = TopologyNodeExport.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[RequestProblemDetails | TopologyNodeExport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain: str,
    node: str,
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | TopologyNodeExport]:
    """ Retrieve a node from a domain's topology

     Returns the node export matching the given SafeID within the specified domain

    Args:
        domain (str):
        node (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | TopologyNodeExport]
     """


    kwargs = _get_kwargs(
        domain=domain,
node=node,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    domain: str,
    node: str,
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | TopologyNodeExport | None:
    """ Retrieve a node from a domain's topology

     Returns the node export matching the given SafeID within the specified domain

    Args:
        domain (str):
        node (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | TopologyNodeExport
     """


    return sync_detailed(
        domain=domain,
node=node,
client=client,

    ).parsed

async def asyncio_detailed(
    domain: str,
    node: str,
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | TopologyNodeExport]:
    """ Retrieve a node from a domain's topology

     Returns the node export matching the given SafeID within the specified domain

    Args:
        domain (str):
        node (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | TopologyNodeExport]
     """


    kwargs = _get_kwargs(
        domain=domain,
node=node,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    domain: str,
    node: str,
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | TopologyNodeExport | None:
    """ Retrieve a node from a domain's topology

     Returns the node export matching the given SafeID within the specified domain

    Args:
        domain (str):
        node (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | TopologyNodeExport
     """


    return (await asyncio_detailed(
        domain=domain,
node=node,
client=client,

    )).parsed
