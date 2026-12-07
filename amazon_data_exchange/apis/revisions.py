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
from ..errors.create_revision_error import CreateRevisionErrorBody, create_revision_error_mapper
from ..errors.delete_revision_error import DeleteRevisionErrorBody, delete_revision_error_mapper
from ..errors.get_revision_error import GetRevisionErrorBody, get_revision_error_mapper
from ..errors.list_data_set_revisions_error import ListDataSetRevisionsErrorBody, list_data_set_revisions_error_mapper
from ..errors.update_revision_error import UpdateRevisionErrorBody, update_revision_error_mapper
from ..models.create_revision_response import CreateRevisionResponse
from ..models.get_revision_response import GetRevisionResponse
from ..models.list_data_set_revisions_response import ListDataSetRevisionsResponse
from ..models.update_revision_response import UpdateRevisionResponse
from ..models.v1_data_sets_revisions_request import V1DataSetsRevisionsRequest, V1DataSetsRevisionsRequestDict
from ..models.v1_data_sets_revisions_request_update_revision import (
    V1DataSetsRevisionsRequestUpdateRevision,
    V1DataSetsRevisionsRequestUpdateRevisionDict,
)
from ..server.server import Server


class Revisions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RevisionsWithRawResponse(client, server, auth)

    def create_revision(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRevisionResponse:
        """This operation creates a revision for a data set.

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
        return unwrap(self._with_raw_response.create_revision(data_set_id, body=body, request_options=request_options))

    def delete_revision(
        self, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """This operation deletes a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_revision(data_set_id, revision_id, request_options=request_options)
        )

    def get_revision(
        self, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRevisionResponse:
        """This operation returns information about a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_revision(data_set_id, revision_id, request_options=request_options))

    def list_data_set_revisions(
        self,
        data_set_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSetRevisionsResponse:
        """This operation lists a data set's revisions sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_set_revisions(
                data_set_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRevisionResponse:
        """This operation updates a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_revision(
                data_set_id, revision_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RevisionsWithRawResponse:
        return self._with_raw_response


class AsyncRevisions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRevisionsWithRawResponse(client, server, auth)

    async def create_revision(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRevisionResponse:
        """This operation creates a revision for a data set.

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
            await self._with_raw_response.create_revision(data_set_id, body=body, request_options=request_options)
        )

    async def delete_revision(
        self, data_set_id: str, revision_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """This operation deletes a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_revision(data_set_id, revision_id, request_options=request_options)
        )

    async def get_revision(
        self, data_set_id: str, revision_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRevisionResponse:
        """This operation returns information about a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_revision(data_set_id, revision_id, request_options=request_options)
        )

    async def list_data_set_revisions(
        self,
        data_set_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSetRevisionsResponse:
        """This operation lists a data set's revisions sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_set_revisions(
                data_set_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRevisionResponse:
        """This operation updates a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_revision(
                data_set_id, revision_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRevisionsWithRawResponse:
        return self._with_raw_response


class RevisionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_revision(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRevisionResponse, CreateRevisionErrorBody]:
        """This operation creates a revision for a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRevisionResponse],
            error_mapper=create_revision_error_mapper,
            request_options=request_options,
        )

    def delete_revision(
        self, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRevisionErrorBody]:
        """This operation deletes a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_revision_error_mapper,
            request_options=request_options,
        )

    def get_revision(
        self, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRevisionResponse, GetRevisionErrorBody]:
        """This operation returns information about a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRevisionResponse],
            error_mapper=get_revision_error_mapper,
            request_options=request_options,
        )

    def list_data_set_revisions(
        self,
        data_set_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetRevisionsResponse, ListDataSetRevisionsErrorBody]:
        """This operation lists a data set's revisions sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions"),
            path_params=[param[str]("DataSetId", data_set_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSetRevisionsResponse],
            error_mapper=list_data_set_revisions_error_mapper,
            request_options=request_options,
        )

    def update_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRevisionResponse, UpdateRevisionErrorBody]:
        """This operation updates a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRevisionResponse],
            error_mapper=update_revision_error_mapper,
            request_options=request_options,
        )


class AsyncRevisionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_revision(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRevisionResponse, CreateRevisionErrorBody]:
        """This operation creates a revision for a data set.

        Args:
            data_set_id: The unique identifier for a data set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRevisionResponse],
            error_mapper=create_revision_error_mapper,
            request_options=request_options,
        )

    async def delete_revision(
        self, data_set_id: str, revision_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRevisionErrorBody]:
        """This operation deletes a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_revision_error_mapper,
            request_options=request_options,
        )

    async def get_revision(
        self, data_set_id: str, revision_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRevisionResponse, GetRevisionErrorBody]:
        """This operation returns information about a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRevisionResponse],
            error_mapper=get_revision_error_mapper,
            request_options=request_options,
        )

    async def list_data_set_revisions(
        self,
        data_set_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetRevisionsResponse, ListDataSetRevisionsErrorBody]:
        """This operation lists a data set's revisions sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions"),
            path_params=[param[str]("DataSetId", data_set_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSetRevisionsResponse],
            error_mapper=list_data_set_revisions_error_mapper,
            request_options=request_options,
        )

    async def update_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRevisionResponse, UpdateRevisionErrorBody]:
        """This operation updates a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRevisionResponse],
            error_mapper=update_revision_error_mapper,
            request_options=request_options,
        )
