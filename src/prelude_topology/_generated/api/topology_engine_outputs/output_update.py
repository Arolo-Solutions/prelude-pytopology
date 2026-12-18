from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.models_output import ModelsOutput
from ...models.output_api_output_update_request import OutputApiOutputUpdateRequest
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    output_id: int,
    *,
    body: OutputApiOutputUpdateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/outputs/{output_id}".format(output_id=quote(str(output_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ModelsOutput | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = ModelsOutput.from_dict(response.json())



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
    body: OutputApiOutputUpdateRequest,

) -> Response[ModelsOutput | RequestProblemDetails]:
    """ Update output

     Update an existing output configuration

    Args:
        output_id (int):
        body (OutputApiOutputUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsOutput | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        output_id=output_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    output_id: int,
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputUpdateRequest,

) -> ModelsOutput | RequestProblemDetails | None:
    """ Update output

     Update an existing output configuration

    Args:
        output_id (int):
        body (OutputApiOutputUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsOutput | RequestProblemDetails
     """


    return sync_detailed(
        output_id=output_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    output_id: int,
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputUpdateRequest,

) -> Response[ModelsOutput | RequestProblemDetails]:
    """ Update output

     Update an existing output configuration

    Args:
        output_id (int):
        body (OutputApiOutputUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsOutput | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        output_id=output_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    output_id: int,
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputUpdateRequest,

) -> ModelsOutput | RequestProblemDetails | None:
    """ Update output

     Update an existing output configuration

    Args:
        output_id (int):
        body (OutputApiOutputUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsOutput | RequestProblemDetails
     """


    return (await asyncio_detailed(
        output_id=output_id,
client=client,
body=body,

    )).parsed
