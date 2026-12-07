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
from ..errors.create_data_set_error import CreateDataSetErrorBody, create_data_set_error_mapper
from ..errors.delete_data_set_error import DeleteDataSetErrorBody, delete_data_set_error_mapper
from ..errors.get_data_set_error import GetDataSetErrorBody, get_data_set_error_mapper
from ..errors.list_data_sets_error import ListDataSetsErrorBody, list_data_sets_error_mapper
from ..errors.update_data_set_error import UpdateDataSetErrorBody, update_data_set_error_mapper
from ..models.create_data_set_response import CreateDataSetResponse
from ..models.get_data_set_response import GetDataSetResponse
from ..models.list_data_sets_response import ListDataSetsResponse
from ..models.update_data_set_response import UpdateDataSetResponse
from ..models.v1_data_sets_request import V1DataSetsRequest, V1DataSetsRequestDict
from ..models.v1_data_sets_request_update_data_set import (
    V1DataSetsRequestUpdateDataSet,
    V1DataSetsRequestUpdateDataSetDict,
)
from ..server.server import Server


class Datasets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DatasetsWithRawResponse(client, server, auth)

    def create_data_set(
        self,
        *,
        body: V1DataSetsRequest | V1DataSetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataSetResponse:
        """This operation creates a data set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceLimitExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceLimitExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_data_set(body=body, request_options=request_options))

    def delete_data_set(self, data_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """This operation deletes a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_data_set(data_set_id, request_options=request_options))

    def get_data_set(
        self, data_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSetResponse:
        """This operation returns information about a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_data_set(data_set_id, request_options=request_options))

    def list_data_sets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        origin: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSetsResponse:
        """This operation lists your data sets. When listing by origin OWNED, results are sorted by CreatedAt in
        descending order. When listing by origin ENTITLED, there is no order.

        Args:
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            origin: A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the
                account (for subscribers).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_sets(
                max_results=max_results, next_token=next_token, origin=origin, request_options=request_options
            ),
        )

    def update_data_set(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataSetResponse:
        """This operation updates a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_data_set(data_set_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DatasetsWithRawResponse:
        return self._with_raw_response


class AsyncDatasets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDatasetsWithRawResponse(client, server, auth)

    async def create_data_set(
        self,
        *,
        body: V1DataSetsRequest | V1DataSetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataSetResponse:
        """This operation creates a data set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceLimitExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceLimitExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_data_set(body=body, request_options=request_options))

    async def delete_data_set(
        self, data_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """This operation deletes a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_data_set(data_set_id, request_options=request_options))

    async def get_data_set(
        self, data_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSetResponse:
        """This operation returns information about a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_data_set(data_set_id, request_options=request_options))

    async def list_data_sets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        origin: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSetsResponse:
        """This operation lists your data sets. When listing by origin OWNED, results are sorted by CreatedAt in
        descending order. When listing by origin ENTITLED, there is no order.

        Args:
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            origin: A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the
                account (for subscribers).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_sets(
                max_results=max_results, next_token=next_token, origin=origin, request_options=request_options
            ),
        )

    async def update_data_set(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataSetResponse:
        """This operation updates a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_set(data_set_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDatasetsWithRawResponse:
        return self._with_raw_response


class DatasetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_set(
        self,
        *,
        body: V1DataSetsRequest | V1DataSetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSetResponse, CreateDataSetErrorBody]:
        """This operation creates a data set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRequest | V1DataSetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataSetResponse],
            error_mapper=create_data_set_error_mapper,
            request_options=request_options,
        )

    def delete_data_set(
        self, data_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDataSetErrorBody]:
        """This operation deletes a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-sets/{DataSetId}"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_data_set_error_mapper,
            request_options=request_options,
        )

    def get_data_set(
        self, data_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetResponse, GetDataSetErrorBody]:
        """This operation returns information about a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}"),
            path_params=[param[str]("DataSetId", data_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSetResponse],
            error_mapper=get_data_set_error_mapper,
            request_options=request_options,
        )

    def list_data_sets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        origin: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]:
        """This operation lists your data sets. When listing by origin OWNED, results are sorted by CreatedAt in
        descending order. When listing by origin ENTITLED, there is no order.

        Args:
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            origin: A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the
                account (for subscribers).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("origin", origin),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSetsResponse],
            error_mapper=list_data_sets_error_mapper,
            request_options=request_options,
        )

    def update_data_set(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSetResponse, UpdateDataSetErrorBody]:
        """This operation updates a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/data-sets/{DataSetId}"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataSetResponse],
            error_mapper=update_data_set_error_mapper,
            request_options=request_options,
        )


class AsyncDatasetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_set(
        self,
        *,
        body: V1DataSetsRequest | V1DataSetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSetResponse, CreateDataSetErrorBody]:
        """This operation creates a data set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRequest | V1DataSetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataSetResponse],
            error_mapper=create_data_set_error_mapper,
            request_options=request_options,
        )

    async def delete_data_set(
        self, data_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDataSetErrorBody]:
        """This operation deletes a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-sets/{DataSetId}"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_data_set_error_mapper,
            request_options=request_options,
        )

    async def get_data_set(
        self, data_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetResponse, GetDataSetErrorBody]:
        """This operation returns information about a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}"),
            path_params=[param[str]("DataSetId", data_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSetResponse],
            error_mapper=get_data_set_error_mapper,
            request_options=request_options,
        )

    async def list_data_sets(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        origin: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]:
        """This operation lists your data sets. When listing by origin OWNED, results are sorted by CreatedAt in
        descending order. When listing by origin ENTITLED, there is no order.

        Args:
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            origin: A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the
                account (for subscribers).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("origin", origin),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSetsResponse],
            error_mapper=list_data_sets_error_mapper,
            request_options=request_options,
        )

    async def update_data_set(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSetResponse, UpdateDataSetErrorBody]:
        """This operation updates a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/data-sets/{DataSetId}"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataSetResponse],
            error_mapper=update_data_set_error_mapper,
            request_options=request_options,
        )
