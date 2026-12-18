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
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    name: str,
    *,
    body: PathcompApiDefinitionBody,
    if_match: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/path-computation/custom-algorithms/{name}".format(name=quote(str(name), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompApiAlgorithmAnswer.from_dict(response.json())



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

    if response.status_code == 404:
        response_404 = RequestProblemDetails.from_dict(response.json())



        return response_404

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
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,
    if_match: str | Unset = UNSET,

) -> Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]:
    """ Update a custom algorithm

     Replaces the definition of a custom algorithm and bumps its version (spec 4.11): only a save creates
    a version, a change of enabled in the body included (PUT …/{name}/enabled changes the state alone,
    without a version). Without enabled in the body, the stored state is kept. The name cannot change:
    the body leaves it out or gives the same name. Refused like a create when a check fails. With an If-
    Match header holding the version the client read ("4", as in the ETag of the answers), the update is
    refused with a 409 conflict when the stored version is another one; without it, any version is
    replaced.

    Args:
        name (str):
        if_match (str | Unset):
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,
body=body,
if_match=if_match,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,
    if_match: str | Unset = UNSET,

) -> PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    """ Update a custom algorithm

     Replaces the definition of a custom algorithm and bumps its version (spec 4.11): only a save creates
    a version, a change of enabled in the body included (PUT …/{name}/enabled changes the state alone,
    without a version). Without enabled in the body, the stored state is kept. The name cannot change:
    the body leaves it out or gives the same name. Refused like a create when a check fails. With an If-
    Match header holding the version the client read ("4", as in the ETag of the answers), the update is
    refused with a 409 conflict when the stored version is another one; without it, any version is
    replaced.

    Args:
        name (str):
        if_match (str | Unset):
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails
     """


    return sync_detailed(
        name=name,
client=client,
body=body,
if_match=if_match,

    ).parsed

async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,
    if_match: str | Unset = UNSET,

) -> Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]:
    """ Update a custom algorithm

     Replaces the definition of a custom algorithm and bumps its version (spec 4.11): only a save creates
    a version, a change of enabled in the body included (PUT …/{name}/enabled changes the state alone,
    without a version). Without enabled in the body, the stored state is kept. The name cannot change:
    the body leaves it out or gives the same name. Refused like a create when a check fails. With an If-
    Match header holding the version the client read ("4", as in the ETag of the answers), the update is
    refused with a 409 conflict when the stored version is another one; without it, any version is
    replaced.

    Args:
        name (str):
        if_match (str | Unset):
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,
body=body,
if_match=if_match,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiDefinitionBody,
    if_match: str | Unset = UNSET,

) -> PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails | None:
    """ Update a custom algorithm

     Replaces the definition of a custom algorithm and bumps its version (spec 4.11): only a save creates
    a version, a change of enabled in the body included (PUT …/{name}/enabled changes the state alone,
    without a version). Without enabled in the body, the stored state is kept. The name cannot change:
    the body leaves it out or gives the same name. Refused like a create when a check fails. With an If-
    Match header holding the version the client read ("4", as in the ETag of the answers), the update is
    refused with a 409 conflict when the stored version is another one; without it, any version is
    replaced.

    Args:
        name (str):
        if_match (str | Unset):
        body (PathcompApiDefinitionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | PathcompApiDefinitionProblem | RequestProblemDetails
     """


    return (await asyncio_detailed(
        name=name,
client=client,
body=body,
if_match=if_match,

    )).parsed
