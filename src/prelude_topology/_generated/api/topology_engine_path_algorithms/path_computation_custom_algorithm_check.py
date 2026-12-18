from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_check_result import PathcompApiCheckResult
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
        "url": "/api/path-computation/custom-algorithms/check",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompApiCheckResult.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = PathcompApiDefinitionProblem.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails]:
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

) -> Response[PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails]:
    """ Check a custom algorithm

     Runs the checks of a save on a definition without saving it (spec 9.6 Check, 4.11): the name, the
    capabilities, the enabled parts against them, the parameter declaration, and the compilation of
    every enabled part, which defines compute. The code is compiled even when another member is refused.
    Whether the name is already taken is checked by the save only. A refused definition is the 400
    invalid-request problem of a refused save (errors, details.code-errors).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails]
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

) -> PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    """ Check a custom algorithm

     Runs the checks of a save on a definition without saving it (spec 9.6 Check, 4.11): the name, the
    capabilities, the enabled parts against them, the parameter declaration, and the compilation of
    every enabled part, which defines compute. The code is compiled even when another member is refused.
    Whether the name is already taken is checked by the save only. A refused definition is the 400
    invalid-request problem of a refused save (errors, details.code-errors).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,

) -> Response[PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails]:
    """ Check a custom algorithm

     Runs the checks of a save on a definition without saving it (spec 9.6 Check, 4.11): the name, the
    capabilities, the enabled parts against them, the parameter declaration, and the compilation of
    every enabled part, which defines compute. The code is compiled even when another member is refused.
    Whether the name is already taken is checked by the save only. A refused definition is the 400
    invalid-request problem of a refused save (errors, details.code-errors).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails]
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

) -> PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    """ Check a custom algorithm

     Runs the checks of a save on a definition without saving it (spec 9.6 Check, 4.11): the name, the
    capabilities, the enabled parts against them, the parameter declaration, and the compilation of
    every enabled part, which defines compute. The code is compiled even when another member is refused.
    Whether the name is already taken is checked by the save only. A refused definition is the 400
    invalid-request problem of a refused save (errors, details.code-errors).

    Args:
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiCheckResult | PathcompApiDefinitionProblem | RequestProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
