from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_domain_algorithms import PathcompDomainAlgorithms
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    domain: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/path-computation/domains/{domain}/algorithms".format(domain=quote(str(domain), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompDomainAlgorithms | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompDomainAlgorithms.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompDomainAlgorithms | RequestProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> Response[PathcompDomainAlgorithms | RequestProblemDetails]:
    """ Algorithms of a domain

     Algorithms usable in a domain (spec 7.1): winning FAD per scope, native metric, participating node
    and usable link counts per dataplane, SR-MPLS / SRv6 coverage, inconsistencies.

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompDomainAlgorithms | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        domain=domain,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> PathcompDomainAlgorithms | RequestProblemDetails | None:
    """ Algorithms of a domain

     Algorithms usable in a domain (spec 7.1): winning FAD per scope, native metric, participating node
    and usable link counts per dataplane, SR-MPLS / SRv6 coverage, inconsistencies.

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompDomainAlgorithms | RequestProblemDetails
     """


    return sync_detailed(
        domain=domain,
client=client,

    ).parsed

async def asyncio_detailed(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> Response[PathcompDomainAlgorithms | RequestProblemDetails]:
    """ Algorithms of a domain

     Algorithms usable in a domain (spec 7.1): winning FAD per scope, native metric, participating node
    and usable link counts per dataplane, SR-MPLS / SRv6 coverage, inconsistencies.

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompDomainAlgorithms | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        domain=domain,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    domain: str,
    *,
    client: AuthenticatedClient,

) -> PathcompDomainAlgorithms | RequestProblemDetails | None:
    """ Algorithms of a domain

     Algorithms usable in a domain (spec 7.1): winning FAD per scope, native metric, participating node
    and usable link counts per dataplane, SR-MPLS / SRv6 coverage, inconsistencies.

    Args:
        domain (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompDomainAlgorithms | RequestProblemDetails
     """


    return (await asyncio_detailed(
        domain=domain,
client=client,

    )).parsed
