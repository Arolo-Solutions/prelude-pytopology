from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.models_output import ModelsOutput
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    output_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/outputs/{output_id}".format(output_id=quote(str(output_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ModelsOutput | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = ModelsOutput.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ModelsOutput | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    output_id: int,
    *,
    client: AuthenticatedClient,

) -> Response[ModelsOutput | RequestProblemDetails]:
    """ Retrieve output

     Get a output by its ID

    Args:
        output_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsOutput | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        output_id=output_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    output_id: int,
    *,
    client: AuthenticatedClient,

) -> ModelsOutput | RequestProblemDetails | None:
    """ Retrieve output

     Get a output by its ID

    Args:
        output_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsOutput | RequestProblemDetails
     """


    return sync_detailed(
        output_id=output_id,
client=client,

    ).parsed

async def asyncio_detailed(
    output_id: int,
    *,
    client: AuthenticatedClient,

) -> Response[ModelsOutput | RequestProblemDetails]:
    """ Retrieve output

     Get a output by its ID

    Args:
        output_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsOutput | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        output_id=output_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    output_id: int,
    *,
    client: AuthenticatedClient,

) -> ModelsOutput | RequestProblemDetails | None:
    """ Retrieve output

     Get a output by its ID

    Args:
        output_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsOutput | RequestProblemDetails
     """


    return (await asyncio_detailed(
        output_id=output_id,
client=client,

    )).parsed
