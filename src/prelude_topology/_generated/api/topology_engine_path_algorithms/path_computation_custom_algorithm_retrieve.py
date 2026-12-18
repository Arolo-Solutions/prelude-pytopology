from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_algorithm_answer import PathcompApiAlgorithmAnswer
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    name: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/path-computation/custom-algorithms/{name}".format(name=quote(str(name), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiAlgorithmAnswer | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompApiAlgorithmAnswer.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompApiAlgorithmAnswer | RequestProblemDetails]:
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

) -> Response[PathcompApiAlgorithmAnswer | RequestProblemDetails]:
    """ Retrieve a custom algorithm

     One custom algorithm, enabled or not, code included, with the run-time counters of its current
    version when monitor is on (spec 7.1, 4.11 Monitoring).

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    name: str,
    *,
    client: AuthenticatedClient,

) -> PathcompApiAlgorithmAnswer | RequestProblemDetails | None:
    """ Retrieve a custom algorithm

     One custom algorithm, enabled or not, code included, with the run-time counters of its current
    version when monitor is on (spec 7.1, 4.11 Monitoring).

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | RequestProblemDetails
     """


    return sync_detailed(
        name=name,
client=client,

    ).parsed

async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient,

) -> Response[PathcompApiAlgorithmAnswer | RequestProblemDetails]:
    """ Retrieve a custom algorithm

     One custom algorithm, enabled or not, code included, with the run-time counters of its current
    version when monitor is on (spec 7.1, 4.11 Monitoring).

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient,

) -> PathcompApiAlgorithmAnswer | RequestProblemDetails | None:
    """ Retrieve a custom algorithm

     One custom algorithm, enabled or not, code included, with the run-time counters of its current
    version when monitor is on (spec 7.1, 4.11 Monitoring).

    Args:
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | RequestProblemDetails
     """


    return (await asyncio_detailed(
        name=name,
client=client,

    )).parsed
