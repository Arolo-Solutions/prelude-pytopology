from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_call_log import PathcompApiCallLog
from ...models.pathcomp_api_problem import PathcompApiProblem
from ...models.request_problem_details import RequestProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    name: str,
    *,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["sort"] = sort

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/path-computation/custom-algorithms/{name}/calls".format(name=quote(str(name), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompApiCallLog.from_dict(response.json())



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

    if response.status_code == 404:
        response_404 = RequestProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    *,
    client: AuthenticatedClient,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails]:
    """ Call log of a custom algorithm

     The call log of the current version of a custom algorithm (spec 7.1, 4.11 Monitoring), newest first:
    kept in memory by this TE instance with monitor on, for the calls through POST /api/path-computation
    (test runs are not measured), at most custom-monitor-calls entries, emptied when a version is saved
    and when TE restarts. With monitor off, monitor is false and calls is empty.

    Args:
        name (str):
        status (str | Unset):
        sort (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,
status=status,
sort=sort,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    name: str,
    *,
    client: AuthenticatedClient,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails | None:
    """ Call log of a custom algorithm

     The call log of the current version of a custom algorithm (spec 7.1, 4.11 Monitoring), newest first:
    kept in memory by this TE instance with monitor on, for the calls through POST /api/path-computation
    (test runs are not measured), at most custom-monitor-calls entries, emptied when a version is saved
    and when TE restarts. With monitor off, monitor is false and calls is empty.

    Args:
        name (str):
        status (str | Unset):
        sort (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails
     """


    return sync_detailed(
        name=name,
client=client,
status=status,
sort=sort,
limit=limit,

    ).parsed

async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails]:
    """ Call log of a custom algorithm

     The call log of the current version of a custom algorithm (spec 7.1, 4.11 Monitoring), newest first:
    kept in memory by this TE instance with monitor on, for the calls through POST /api/path-computation
    (test runs are not measured), at most custom-monitor-calls entries, emptied when a version is saved
    and when TE restarts. With monitor off, monitor is false and calls is empty.

    Args:
        name (str):
        status (str | Unset):
        sort (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,
status=status,
sort=sort,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails | None:
    """ Call log of a custom algorithm

     The call log of the current version of a custom algorithm (spec 7.1, 4.11 Monitoring), newest first:
    kept in memory by this TE instance with monitor on, for the calls through POST /api/path-computation
    (test runs are not measured), at most custom-monitor-calls entries, emptied when a version is saved
    and when TE restarts. With monitor off, monitor is false and calls is empty.

    Args:
        name (str):
        status (str | Unset):
        sort (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiCallLog | PathcompApiProblem | RequestProblemDetails
     """


    return (await asyncio_detailed(
        name=name,
client=client,
status=status,
sort=sort,
limit=limit,

    )).parsed
