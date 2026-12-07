from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_data_grant_error import CreateDataGrantErrorBody, create_data_grant_error_mapper
from ..errors.delete_data_grant_error import DeleteDataGrantErrorBody, delete_data_grant_error_mapper
from ..errors.get_data_grant_error import GetDataGrantErrorBody, get_data_grant_error_mapper
from ..errors.list_data_grants_error import ListDataGrantsErrorBody, list_data_grants_error_mapper
from ..models.create_data_grant_response import CreateDataGrantResponse
from ..models.get_data_grant_response import GetDataGrantResponse
from ..models.list_data_grants_response import ListDataGrantsResponse
from ..models.v1_data_grants_request import V1DataGrantsRequest, V1DataGrantsRequestDict
from ..server.server import Server


class DataGrants:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataGrantsWithRawResponse(client, server, auth)

    def create_data_grant(
        self,
        *,
        body: V1DataGrantsRequest | V1DataGrantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataGrantResponse:
        """This operation creates a data grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceLimitExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_data_grant(body=body, request_options=request_options))

    def delete_data_grant(self, data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """This operation deletes a data grant.

        Args:
            data_grant_id: The ID of the data grant to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_data_grant(data_grant_id, request_options=request_options))

    def get_data_grant(
        self, data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataGrantResponse:
        """This operation returns information about a data grant.

        Args:
            data_grant_id: The ID of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_data_grant(data_grant_id, request_options=request_options))

    def list_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataGrantsResponse:
        """This operation returns information about all data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_grants(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataGrantsWithRawResponse:
        return self._with_raw_response


class AsyncDataGrants:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataGrantsWithRawResponse(client, server, auth)

    async def create_data_grant(
        self,
        *,
        body: V1DataGrantsRequest | V1DataGrantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataGrantResponse:
        """This operation creates a data grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceLimitExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_data_grant(body=body, request_options=request_options))

    async def delete_data_grant(
        self, data_grant_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """This operation deletes a data grant.

        Args:
            data_grant_id: The ID of the data grant to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_data_grant(data_grant_id, request_options=request_options))

    async def get_data_grant(
        self, data_grant_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataGrantResponse:
        """This operation returns information about a data grant.

        Args:
            data_grant_id: The ID of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_data_grant(data_grant_id, request_options=request_options))

    async def list_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataGrantsResponse:
        """This operation returns information about all data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_grants(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataGrantsWithRawResponse:
        return self._with_raw_response


class DataGrantsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_grant(
        self,
        *,
        body: V1DataGrantsRequest | V1DataGrantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataGrantResponse, CreateDataGrantErrorBody]:
        """This operation creates a data grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-grants"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataGrantsRequest | V1DataGrantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataGrantResponse],
            error_mapper=create_data_grant_error_mapper,
            request_options=request_options,
        )

    def delete_data_grant(
        self, data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDataGrantErrorBody]:
        """This operation deletes a data grant.

        Args:
            data_grant_id: The ID of the data grant to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-grants/{DataGrantId}"),
            path_params=[param[str]("DataGrantId", data_grant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_data_grant_error_mapper,
            request_options=request_options,
        )

    def get_data_grant(
        self, data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataGrantResponse, GetDataGrantErrorBody]:
        """This operation returns information about a data grant.

        Args:
            data_grant_id: The ID of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-grants/{DataGrantId}"),
            path_params=[param[str]("DataGrantId", data_grant_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataGrantResponse],
            error_mapper=get_data_grant_error_mapper,
            request_options=request_options,
        )

    def list_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataGrantsResponse, ListDataGrantsErrorBody]:
        """This operation returns information about all data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-grants"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataGrantsResponse],
            error_mapper=list_data_grants_error_mapper,
            request_options=request_options,
        )


class AsyncDataGrantsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_grant(
        self,
        *,
        body: V1DataGrantsRequest | V1DataGrantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataGrantResponse, CreateDataGrantErrorBody]:
        """This operation creates a data grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-grants"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataGrantsRequest | V1DataGrantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataGrantResponse],
            error_mapper=create_data_grant_error_mapper,
            request_options=request_options,
        )

    async def delete_data_grant(
        self, data_grant_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDataGrantErrorBody]:
        """This operation deletes a data grant.

        Args:
            data_grant_id: The ID of the data grant to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-grants/{DataGrantId}"),
            path_params=[param[str]("DataGrantId", data_grant_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_data_grant_error_mapper,
            request_options=request_options,
        )

    async def get_data_grant(
        self, data_grant_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataGrantResponse, GetDataGrantErrorBody]:
        """This operation returns information about a data grant.

        Args:
            data_grant_id: The ID of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-grants/{DataGrantId}"),
            path_params=[param[str]("DataGrantId", data_grant_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataGrantResponse],
            error_mapper=get_data_grant_error_mapper,
            request_options=request_options,
        )

    async def list_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataGrantsResponse, ListDataGrantsErrorBody]:
        """This operation returns information about all data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-grants"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataGrantsResponse],
            error_mapper=list_data_grants_error_mapper,
            request_options=request_options,
        )
