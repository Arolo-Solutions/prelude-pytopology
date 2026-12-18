from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pathcomp_api_algorithm_answer import PathcompApiAlgorithmAnswer
from ...models.pathcomp_api_enabled_body import PathcompApiEnabledBody
from ...models.pathcomp_api_problem import PathcompApiProblem
from ...models.request_problem_details import RequestProblemDetails
from typing import cast



def _get_kwargs(
    name: str,
    *,
    body: PathcompApiEnabledBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/path-computation/custom-algorithms/{name}/enabled".format(name=quote(str(name), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails | None:
    if response.status_code == 200:
        response_200 = PathcompApiAlgorithmAnswer.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails]:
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
    body: PathcompApiEnabledBody,

) -> Response[PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails]:
    """ Enable or disable a custom algorithm

     Enables or disables a custom algorithm without creating a version (spec 4.11, 7.1): a state change,
    not a save. The version, the definition, the last change (changed-by, changed-at), the run-time
    counters and the call log stay as they are. No If-Match: the state applies to whatever version is
    stored. A disabled algorithm cannot be run (custom-algorithm-not-found on POST /api/path-
    computation). An unknown algorithm is a plain 404 problem, as on GET …/{name}; a body that is not
    {"enabled": true|false} is a 400 invalid-request problem.

    Args:
        name (str):
        body (PathcompApiEnabledBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiEnabledBody,

) -> PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails | None:
    """ Enable or disable a custom algorithm

     Enables or disables a custom algorithm without creating a version (spec 4.11, 7.1): a state change,
    not a save. The version, the definition, the last change (changed-by, changed-at), the run-time
    counters and the call log stay as they are. No If-Match: the state applies to whatever version is
    stored. A disabled algorithm cannot be run (custom-algorithm-not-found on POST /api/path-
    computation). An unknown algorithm is a plain 404 problem, as on GET …/{name}; a body that is not
    {"enabled": true|false} is a 400 invalid-request problem.

    Args:
        name (str):
        body (PathcompApiEnabledBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails
     """


    return sync_detailed(
        name=name,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiEnabledBody,

) -> Response[PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails]:
    """ Enable or disable a custom algorithm

     Enables or disables a custom algorithm without creating a version (spec 4.11, 7.1): a state change,
    not a save. The version, the definition, the last change (changed-by, changed-at), the run-time
    counters and the call log stay as they are. No If-Match: the state applies to whatever version is
    stored. A disabled algorithm cannot be run (custom-algorithm-not-found on POST /api/path-
    computation). An unknown algorithm is a plain 404 problem, as on GET …/{name}; a body that is not
    {"enabled": true|false} is a 400 invalid-request problem.

    Args:
        name (str):
        body (PathcompApiEnabledBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails]
     """


    kwargs = _get_kwargs(
        name=name,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PathcompApiEnabledBody,

) -> PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails | None:
    """ Enable or disable a custom algorithm

     Enables or disables a custom algorithm without creating a version (spec 4.11, 7.1): a state change,
    not a save. The version, the definition, the last change (changed-by, changed-at), the run-time
    counters and the call log stay as they are. No If-Match: the state applies to whatever version is
    stored. A disabled algorithm cannot be run (custom-algorithm-not-found on POST /api/path-
    computation). An unknown algorithm is a plain 404 problem, as on GET …/{name}; a body that is not
    {"enabled": true|false} is a 400 invalid-request problem.

    Args:
        name (str):
        body (PathcompApiEnabledBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PathcompApiAlgorithmAnswer | PathcompApiProblem | RequestProblemDetails
     """


    return (await asyncio_detailed(
        name=name,
client=client,
body=body,

    )).parsed
