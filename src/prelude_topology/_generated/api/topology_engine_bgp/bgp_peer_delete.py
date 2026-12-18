from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    peer_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/bgp/peers/{peer_id}".format(peer_id=quote(str(peer_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | RequestProblemDetails | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    peer_id: int,
    *,
    client: AuthenticatedClient,

) -> Response[Any | RequestProblemDetails]:
    """ Delete BGP peer

     Delete a BGP peer by ID

    Args:
        peer_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        peer_id=peer_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    peer_id: int,
    *,
    client: AuthenticatedClient,

) -> Any | RequestProblemDetails | None:
    """ Delete BGP peer

     Delete a BGP peer by ID

    Args:
        peer_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RequestProblemDetails
     """


    return sync_detailed(
        peer_id=peer_id,
client=client,

    ).parsed

async def asyncio_detailed(
    peer_id: int,
    *,
    client: AuthenticatedClient,

) -> Response[Any | RequestProblemDetails]:
    """ Delete BGP peer

     Delete a BGP peer by ID

    Args:
        peer_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        peer_id=peer_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    peer_id: int,
    *,
    client: AuthenticatedClient,

) -> Any | RequestProblemDetails | None:
    """ Delete BGP peer

     Delete a BGP peer by ID

    Args:
        peer_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RequestProblemDetails
     """


    return (await asyncio_detailed(
        peer_id=peer_id,
client=client,

    )).parsed
