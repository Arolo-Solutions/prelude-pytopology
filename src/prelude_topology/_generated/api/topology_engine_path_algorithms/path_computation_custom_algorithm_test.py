from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_problem import PathcompApiProblem
from ...models.pathcomp_api_test_run_body import PathcompApiTestRunBody
from ...models.pathcomp_response import PathcompResponse
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    *,
    body: PathcompApiTestRunBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/path-computation/custom-algorithms/test",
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

    if response.status_code == 415:
        response_415 = RequestProblemDetails.from_dict(response.json())



        return response_415

    if response.status_code == 422:
        response_422 = PathcompApiProblem.from_dict(response.json())



        return response_422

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
    body: PathcompApiTestRunBody,

) -> Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]:
    """ Test run a custom algorithm

     Runs a custom algorithm definition, saved or not, on a request (spec 7.1, 4.11): body =
    {"definition": <definition as in a create>, "request": <custom computation request of 7.2>}. The
    answer has the shape of a custom computation answer (7.3) with its logs; its custom-algorithm has no
    version. A refused definition is a 400 invalid-request problem as on save, its pointers under
    #/definition; the errors of the request are those of POST /api/path-computation, their pointers
    under #/request. Test runs are not measured.

    Args:
        body (PathcompApiTestRunBody):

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
    body: PathcompApiTestRunBody,

) -> PathcompApiProblem | PathcompResponse | RequestProblemDetails | None:
    """ Test run a custom algorithm

     Runs a custom algorithm definition, saved or not, on a request (spec 7.1, 4.11): body =
    {"definition": <definition as in a create>, "request": <custom computation request of 7.2>}. The
    answer has the shape of a custom computation answer (7.3) with its logs; its custom-algorithm has no
    version. A refused definition is a 400 invalid-request problem as on save, its pointers under
    #/definition; the errors of the request are those of POST /api/path-computation, their pointers
    under #/request. Test runs are not measured.

    Args:
        body (PathcompApiTestRunBody):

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
    body: PathcompApiTestRunBody,

) -> Response[PathcompApiProblem | PathcompResponse | RequestProblemDetails]:
    """ Test run a custom algorithm

     Runs a custom algorithm definition, saved or not, on a request (spec 7.1, 4.11): body =
    {"definition": <definition as in a create>, "request": <custom computation request of 7.2>}. The
    answer has the shape of a custom computation answer (7.3) with its logs; its custom-algorithm has no
    version. A refused definition is a 400 invalid-request problem as on save, its pointers under
    #/definition; the errors of the request are those of POST /api/path-computation, their pointers
    under #/request. Test runs are not measured.

    Args:
        body (PathcompApiTestRunBody):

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
    body: PathcompApiTestRunBody,

) -> PathcompApiProblem | PathcompResponse | RequestProblemDetails | None:
    """ Test run a custom algorithm

     Runs a custom algorithm definition, saved or not, on a request (spec 7.1, 4.11): body =
    {"definition": <definition as in a create>, "request": <custom computation request of 7.2>}. The
    answer has the shape of a custom computation answer (7.3) with its logs; its custom-algorithm has no
    version. A refused definition is a 400 invalid-request problem as on save, its pointers under
    #/definition; the errors of the request are those of POST /api/path-computation, their pointers
    under #/request. Test runs are not measured.

    Args:
        body (PathcompApiTestRunBody):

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
