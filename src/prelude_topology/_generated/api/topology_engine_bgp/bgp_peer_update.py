from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bgp_api_bgp_peer_update_request import BgpApiBGPPeerUpdateRequest
from ...models.models_bgp_peer import ModelsBGPPeer
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    peer_id: int,
    *,
    body: BgpApiBGPPeerUpdateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/bgp/peers/{peer_id}".format(peer_id=quote(str(peer_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ModelsBGPPeer | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = ModelsBGPPeer.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = RequestProblemDetails.from_dict(response.json())



        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ModelsBGPPeer | RequestProblemDetails]:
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
    body: BgpApiBGPPeerUpdateRequest,

) -> Response[ModelsBGPPeer | RequestProblemDetails]:
    """ Update BGP peer

     Update an existing BGP peer configuration

    Args:
        peer_id (int):
        body (BgpApiBGPPeerUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsBGPPeer | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        peer_id=peer_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    peer_id: int,
    *,
    client: AuthenticatedClient,
    body: BgpApiBGPPeerUpdateRequest,

) -> ModelsBGPPeer | RequestProblemDetails | None:
    """ Update BGP peer

     Update an existing BGP peer configuration

    Args:
        peer_id (int):
        body (BgpApiBGPPeerUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsBGPPeer | RequestProblemDetails
     """


    return sync_detailed(
        peer_id=peer_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    peer_id: int,
    *,
    client: AuthenticatedClient,
    body: BgpApiBGPPeerUpdateRequest,

) -> Response[ModelsBGPPeer | RequestProblemDetails]:
    """ Update BGP peer

     Update an existing BGP peer configuration

    Args:
        peer_id (int):
        body (BgpApiBGPPeerUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsBGPPeer | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        peer_id=peer_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    peer_id: int,
    *,
    client: AuthenticatedClient,
    body: BgpApiBGPPeerUpdateRequest,

) -> ModelsBGPPeer | RequestProblemDetails | None:
    """ Update BGP peer

     Update an existing BGP peer configuration

    Args:
        peer_id (int):
        body (BgpApiBGPPeerUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsBGPPeer | RequestProblemDetails
     """


    return (await asyncio_detailed(
        peer_id=peer_id,
client=client,
body=body,

    )).parsed
