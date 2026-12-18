from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.history_entry import HistoryEntry
from ...models.pathcomp_api_history_body import PathcompApiHistoryBody
from ...models.pathcomp_api_problem import PathcompApiProblem
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    *,
    body: PathcompApiHistoryBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/path-computation/history",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails | None:
    if response.status_code == 201:
        response_201 = HistoryEntry.from_dict(response.json())



        return response_201

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompApiHistoryBody,

) -> Response[Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails]:
    """ Add a request to the history of the caller

     Puts a path computation request at the top of the caller's history (spec 9.5) with its outcome: body
    {"request": {...}, "status": 200, "code": null}. An identical request moves to the top instead of
    being added again; the oldest entries past history-size are dropped. With history-size 0 nothing is
    stored (204, and the caller's entries are dropped).

    Args:
        body (PathcompApiHistoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails]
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
    body: PathcompApiHistoryBody,

) -> Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails | None:
    """ Add a request to the history of the caller

     Puts a path computation request at the top of the caller's history (spec 9.5) with its outcome: body
    {"request": {...}, "status": 200, "code": null}. An identical request moves to the top instead of
    being added again; the oldest entries past history-size are dropped. With history-size 0 nothing is
    stored (204, and the caller's entries are dropped).

    Args:
        body (PathcompApiHistoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompApiHistoryBody,

) -> Response[Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails]:
    """ Add a request to the history of the caller

     Puts a path computation request at the top of the caller's history (spec 9.5) with its outcome: body
    {"request": {...}, "status": 200, "code": null}. An identical request moves to the top instead of
    being added again; the oldest entries past history-size are dropped. With history-size 0 nothing is
    stored (204, and the caller's entries are dropped).

    Args:
        body (PathcompApiHistoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails]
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
    body: PathcompApiHistoryBody,

) -> Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails | None:
    """ Add a request to the history of the caller

     Puts a path computation request at the top of the caller's history (spec 9.5) with its outcome: body
    {"request": {...}, "status": 200, "code": null}. An identical request moves to the top instead of
    being added again; the oldest entries past history-size are dropped. With history-size 0 nothing is
    stored (204, and the caller's entries are dropped).

    Args:
        body (PathcompApiHistoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HistoryEntry | PathcompApiProblem | RequestProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
