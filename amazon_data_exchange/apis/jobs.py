from __future__ import annotations

from typing import Any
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
from ..errors.cancel_job_error import CancelJobErrorBody, cancel_job_error_mapper
from ..errors.create_job_error import CreateJobErrorBody, create_job_error_mapper
from ..errors.get_job_error import GetJobErrorBody, get_job_error_mapper
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.start_job_error import StartJobErrorBody, start_job_error_mapper
from ..models.create_job_response import CreateJobResponse
from ..models.get_job_response import GetJobResponse
from ..models.list_jobs_response import ListJobsResponse
from ..models.v1_jobs_request import V1JobsRequest, V1JobsRequestDict
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def cancel_job(self, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """This operation cancels a job. Jobs can be cancelled only when they are in the WAITING state.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.cancel_job(job_id, request_options=request_options))

    def create_job(
        self,
        *,
        body: V1JobsRequest | V1JobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """This operation creates a job.

        Args:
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
        return unwrap(self._with_raw_response.create_job(body=body, request_options=request_options))

    def get_job(self, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetJobResponse:
        """This operation returns information about a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_job(job_id, request_options=request_options))

    def list_jobs(
        self,
        *,
        data_set_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        revision_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """This operation lists your jobs sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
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
            self._with_raw_response.list_jobs(
                data_set_id=data_set_id,
                max_results=max_results,
                next_token=next_token,
                revision_id=revision_id,
                request_options=request_options,
            ),
        )

    def start_job(self, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """This operation starts a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_job(job_id, request_options=request_options))

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def cancel_job(self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """This operation cancels a job. Jobs can be cancelled only when they are in the WAITING state.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.cancel_job(job_id, request_options=request_options))

    async def create_job(
        self,
        *,
        body: V1JobsRequest | V1JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """This operation creates a job.

        Args:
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
        return unwrap(await self._with_raw_response.create_job(body=body, request_options=request_options))

    async def get_job(self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> GetJobResponse:
        """This operation returns information about a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_job(job_id, request_options=request_options))

    async def list_jobs(
        self,
        *,
        data_set_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        revision_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """This operation lists your jobs sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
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
            await self._with_raw_response.list_jobs(
                data_set_id=data_set_id,
                max_results=max_results,
                next_token=next_token,
                revision_id=revision_id,
                request_options=request_options,
            ),
        )

    async def start_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This operation starts a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_job(job_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, CancelJobErrorBody]:
        """This operation cancels a job. Jobs can be cancelled only when they are in the WAITING state.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    def create_job(
        self,
        *,
        body: V1JobsRequest | V1JobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """This operation creates a job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1JobsRequest | V1JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    def get_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResponse, GetJobErrorBody]:
        """This operation returns information about a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        *,
        data_set_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        revision_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """This operation lists your jobs sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/jobs"),
            query_params=[
                param[str | None]("dataSetId", data_set_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("revisionId", revision_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def start_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartJobErrorBody]:
        """This operation starts a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_job_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, CancelJobErrorBody]:
        """This operation cancels a job. Jobs can be cancelled only when they are in the WAITING state.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    async def create_job(
        self,
        *,
        body: V1JobsRequest | V1JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """This operation creates a job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1JobsRequest | V1JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    async def get_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResponse, GetJobErrorBody]:
        """This operation returns information about a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        *,
        data_set_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        revision_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """This operation lists your jobs sorted by CreatedAt in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/jobs"),
            query_params=[
                param[str | None]("dataSetId", data_set_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("revisionId", revision_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartJobErrorBody]:
        """This operation starts a job.

        Args:
            job_id: The unique identifier for a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_job_error_mapper,
            request_options=request_options,
        )
