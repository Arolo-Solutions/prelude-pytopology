from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.models_output import ModelsOutput
from ...models.output_api_output_create_request import OutputApiOutputCreateRequest
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    *,
    body: OutputApiOutputCreateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/outputs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ModelsOutput | RequestProblemDetails | None:
    if response.status_code == 201:
        response_201 = ModelsOutput.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = RequestProblemDetails.from_dict(response.json())



        return response_400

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
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputCreateRequest,

) -> Response[ModelsOutput | RequestProblemDetails]:
    """ Create output

     Create a new output connection

    Args:
        body (OutputApiOutputCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsOutput | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputCreateRequest,

) -> ModelsOutput | RequestProblemDetails | None:
    """ Create output

     Create a new output connection

    Args:
        body (OutputApiOutputCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsOutput | RequestProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputCreateRequest,

) -> Response[ModelsOutput | RequestProblemDetails]:
    """ Create output

     Create a new output connection

    Args:
        body (OutputApiOutputCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelsOutput | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: OutputApiOutputCreateRequest,

) -> ModelsOutput | RequestProblemDetails | None:
    """ Create output

     Create a new output connection

    Args:
        body (OutputApiOutputCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelsOutput | RequestProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
