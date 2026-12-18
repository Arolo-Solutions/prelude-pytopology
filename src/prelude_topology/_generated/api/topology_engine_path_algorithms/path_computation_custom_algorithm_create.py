from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_algorithm_answer import PathcompApiAlgorithmAnswer
from ...models.pathcomp_api_definition_body import PathcompApiDefinitionBody
from ...models.pathcomp_api_definition_problem import PathcompApiDefinitionProblem
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    *,
    body: PathcompApiDefinitionBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/path-computation/custom-algorithms",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    if response.status_code == 201:
        response_201 = PathcompApiAlgorithmAnswer.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = PathcompApiDefinitionProblem.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = RequestProblemDetails.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = RequestProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = RequestProblemDetails.from_dict(response.json())



        return response_409

    if response.status_code == 415:
        response_415 = RequestProblemDetails.from_dict(response.json())



        return response_415

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,

) -> Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]:
    """ Create a custom algorithm

     Creates a custom algorithm at version 1 (spec 4.11). The save is refused with a 400 invalid-request
    problem when a check of 4.11 fails: errors lists every faulty member (pointer, detail, and for a
    parameter its index, name and faulty field), details.code-errors the errors of the code parts (part,
    line, column, message).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]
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
    body: PathcompApiDefinitionBody,

) -> PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    """ Create a custom algorithm

     Creates a custom algorithm at version 1 (spec 4.11). The save is refused with a 400 invalid-request
    problem when a check of 4.11 fails: errors lists every faulty member (pointer, detail, and for a
    parameter its index, name and faulty field), details.code-errors the errors of the code parts (part,
    line, column, message).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,

) -> Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]:
    """ Create a custom algorithm

     Creates a custom algorithm at version 1 (spec 4.11). The save is refused with a 400 invalid-request
    problem when a check of 4.11 fails: errors lists every faulty member (pointer, detail, and for a
    parameter its index, name and faulty field), details.code-errors the errors of the code parts (part,
    line, column, message).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]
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
    body: PathcompApiDefinitionBody,

) -> PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    """ Create a custom algorithm

     Creates a custom algorithm at version 1 (spec 4.11). The save is refused with a 400 invalid-request
    problem when a check of 4.11 fails: errors lists every faulty member (pointer, detail, and for a
    parameter its index, name and faulty field), details.code-errors the errors of the code parts (part,
    line, column, message).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
