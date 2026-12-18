from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/health/metrics",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> RequestProblemDetails | str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if response.status_code == 401:
        response_401 = RequestProblemDetails.from_dict(response.text)



        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[RequestProblemDetails | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | str]:
    """ Health metrics (Prometheus format)

     Returns Prelude TE health and operational metrics in the Prometheus text exposition format (version
    0.0.4). Includes process/build info, Go runtime, CPU usage, BGP peers per state, topology counts per
    domain, output states, licensing status, and the path computation metrics (te_pathcomp_*).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | str]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | str | None:
    """ Health metrics (Prometheus format)

     Returns Prelude TE health and operational metrics in the Prometheus text exposition format (version
    0.0.4). Includes process/build info, Go runtime, CPU usage, BGP peers per state, topology counts per
    domain, output states, licensing status, and the path computation metrics (te_pathcomp_*).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | str
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[RequestProblemDetails | str]:
    """ Health metrics (Prometheus format)

     Returns Prelude TE health and operational metrics in the Prometheus text exposition format (version
    0.0.4). Includes process/build info, Go runtime, CPU usage, BGP peers per state, topology counts per
    domain, output states, licensing status, and the path computation metrics (te_pathcomp_*).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestProblemDetails | str]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> RequestProblemDetails | str | None:
    """ Health metrics (Prometheus format)

     Returns Prelude TE health and operational metrics in the Prometheus text exposition format (version
    0.0.4). Includes process/build info, Go runtime, CPU usage, BGP peers per state, topology counts per
    domain, output states, licensing status, and the path computation metrics (te_pathcomp_*).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestProblemDetails | str
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
