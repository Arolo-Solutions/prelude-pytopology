from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.history_entry import HistoryEntry
from ...models.request_problem_details import RequestProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    domain: list[str] | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_domain: list[str] | Unset = UNSET
    if not isinstance(domain, Unset):
        json_domain = domain


    params["domain"] = json_domain


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/path-computation/history",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> RequestProblemDetails | list[HistoryEntry] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = HistoryEntry.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = RequestProblemDetails.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = RequestProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[RequestProblemDetails | list[HistoryEntry]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    domain: list[str] | Unset = UNSET,

) -> Response[RequestProblemDetails | list[HistoryEntry]]:
    """ Request history of the caller

     The caller's last path computation requests (spec 9.5), newest first, at most history-size of them:
    each with its domain, the request, the HTTP status of its answer, the problem code (null for an
    answer) and its date. Empty when history-size is 0. Filter domain (repeatable): only the requests of
    these domains.

    Args:
        domain (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | list[HistoryEntry]]
     """


    kwargs = _get_kwargs(
        domain=domain,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    domain: list[str] | Unset = UNSET,

) -> RequestProblemDetails | list[HistoryEntry] | None:
    """ Request history of the caller

     The caller's last path computation requests (spec 9.5), newest first, at most history-size of them:
    each with its domain, the request, the HTTP status of its answer, the problem code (null for an
    answer) and its date. Empty when history-size is 0. Filter domain (repeatable): only the requests of
    these domains.

    Args:
        domain (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | list[HistoryEntry]
     """


    return sync_detailed(
        client=client,
domain=domain,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    domain: list[str] | Unset = UNSET,

) -> Response[RequestProblemDetails | list[HistoryEntry]]:
    """ Request history of the caller

     The caller's last path computation requests (spec 9.5), newest first, at most history-size of them:
    each with its domain, the request, the HTTP status of its answer, the problem code (null for an
    answer) and its date. Empty when history-size is 0. Filter domain (repeatable): only the requests of
    these domains.

    Args:
        domain (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | list[HistoryEntry]]
     """


    kwargs = _get_kwargs(
        domain=domain,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    domain: list[str] | Unset = UNSET,

) -> RequestProblemDetails | list[HistoryEntry] | None:
    """ Request history of the caller

     The caller's last path computation requests (spec 9.5), newest first, at most history-size of them:
    each with its domain, the request, the HTTP status of its answer, the problem code (null for an
    answer) and its date. Empty when history-size is 0. Filter domain (repeatable): only the requests of
    these domains.

    Args:
        domain (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | list[HistoryEntry]
     """


    return (await asyncio_detailed(
        client=client,
domain=domain,

    )).parsed
