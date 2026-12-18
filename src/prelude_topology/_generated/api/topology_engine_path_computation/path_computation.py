from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_problem import PathcompApiProblem
from ...models.pathcomp_request import PathcompRequest
from ...models.pathcomp_response import PathcompResponse
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    *,
    body: PathcompRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/path-computation",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiProblem | PathcompResponse | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = PathcompApiProblem.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = RequestProblemDetails.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = RequestProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 413:
        response_413 = RequestProblemDetails.from_dict(response.json())



        return response_413

    if response.status_code == 415:
        response_415 = RequestProblemDetails.from_dict(response.json())



        return response_415

    if response.status_code == 422:
        response_422 = PathcompApiProblem.from_dict(response.json())



        return response_422

    if response.status_code == 500:
        response_500 = PathcompApiProblem.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = PathcompApiProblem.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompRequest,

) -> Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]:
    """ Compute a path

     Computes a path (dynamic computation), resolves a segment list (explicit) or runs a custom
    algorithm, on the current topology of the request's domain and its connected set (spec 7.2, 7.3).
    Every computation is bounded by the request-timeout setting (503 timeout past it). Errors are RFC
    9457 problems with the PCE members code, details and errors (spec 7.4).

    Args:
        body (PathcompRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]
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
    body: PathcompRequest,

) -> PathcompApiProblem | PathcompResponse | RequestProblemDetails | None:
    """ Compute a path

     Computes a path (dynamic computation), resolves a segment list (explicit) or runs a custom
    algorithm, on the current topology of the request's domain and its connected set (spec 7.2, 7.3).
    Every computation is bounded by the request-timeout setting (503 timeout past it). Errors are RFC
    9457 problems with the PCE members code, details and errors (spec 7.4).

    Args:
        body (PathcompRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiProblem | PathcompResponse | RequestProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompRequest,

) -> Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]:
    """ Compute a path

     Computes a path (dynamic computation), resolves a segment list (explicit) or runs a custom
    algorithm, on the current topology of the request's domain and its connected set (spec 7.2, 7.3).
    Every computation is bounded by the request-timeout setting (503 timeout past it). Errors are RFC
    9457 problems with the PCE members code, details and errors (spec 7.4).

    Args:
        body (PathcompRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]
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
    body: PathcompRequest,

) -> PathcompApiProblem | PathcompResponse | RequestProblemDetails | None:
    """ Compute a path

     Computes a path (dynamic computation), resolves a segment list (explicit) or runs a custom
    algorithm, on the current topology of the request's domain and its connected set (spec 7.2, 7.3).
    Every computation is bounded by the request-timeout setting (503 timeout past it). Errors are RFC
    9457 problems with the PCE members code, details and errors (spec 7.4).

    Args:
        body (PathcompRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiProblem | PathcompResponse | RequestProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
