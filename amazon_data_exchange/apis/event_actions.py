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
from ..errors.create_event_action_error import CreateEventActionErrorBody, create_event_action_error_mapper
from ..errors.delete_event_action_error import DeleteEventActionErrorBody, delete_event_action_error_mapper
from ..errors.get_event_action_error import GetEventActionErrorBody, get_event_action_error_mapper
from ..errors.list_event_actions_error import ListEventActionsErrorBody, list_event_actions_error_mapper
from ..errors.update_event_action_error import UpdateEventActionErrorBody, update_event_action_error_mapper
from ..models.create_event_action_response import CreateEventActionResponse
from ..models.get_event_action_response import GetEventActionResponse
from ..models.list_event_actions_response import ListEventActionsResponse
from ..models.update_event_action_response import UpdateEventActionResponse
from ..models.v1_event_actions_request import V1EventActionsRequest, V1EventActionsRequestDict
from ..models.v1_event_actions_request_update_event_action import (
    V1EventActionsRequestUpdateEventAction,
    V1EventActionsRequestUpdateEventActionDict,
)
from ..server.server import Server


class EventActions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventActionsWithRawResponse(client, server, auth)

    def create_event_action(
        self,
        *,
        body: V1EventActionsRequest | V1EventActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEventActionResponse:
        """This operation creates an event action.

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
        return unwrap(self._with_raw_response.create_event_action(body=body, request_options=request_options))

    def delete_event_action(self, event_action_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """This operation deletes the event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_event_action(event_action_id, request_options=request_options))

    def get_event_action(
        self, event_action_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEventActionResponse:
        """This operation retrieves information about an event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_event_action(event_action_id, request_options=request_options))

    def list_event_actions(
        self,
        *,
        event_source_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventActionsResponse:
        """This operation lists your event actions.

        Args:
            event_source_id: The unique identifier for the event source.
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
            self._with_raw_response.list_event_actions(
                event_source_id=event_source_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_event_action(
        self,
        event_action_id: str,
        *,
        body: V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEventActionResponse:
        """This operation updates the event action.

        Args:
            event_action_id: The unique identifier for the event action.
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
            self._with_raw_response.update_event_action(event_action_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EventActionsWithRawResponse:
        return self._with_raw_response


class AsyncEventActions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventActionsWithRawResponse(client, server, auth)

    async def create_event_action(
        self,
        *,
        body: V1EventActionsRequest | V1EventActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEventActionResponse:
        """This operation creates an event action.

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
        return unwrap(await self._with_raw_response.create_event_action(body=body, request_options=request_options))

    async def delete_event_action(
        self, event_action_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """This operation deletes the event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_event_action(event_action_id, request_options=request_options)
        )

    async def get_event_action(
        self, event_action_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEventActionResponse:
        """This operation retrieves information about an event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_event_action(event_action_id, request_options=request_options))

    async def list_event_actions(
        self,
        *,
        event_source_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventActionsResponse:
        """This operation lists your event actions.

        Args:
            event_source_id: The unique identifier for the event source.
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
            await self._with_raw_response.list_event_actions(
                event_source_id=event_source_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_event_action(
        self,
        event_action_id: str,
        *,
        body: V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEventActionResponse:
        """This operation updates the event action.

        Args:
            event_action_id: The unique identifier for the event action.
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
            await self._with_raw_response.update_event_action(
                event_action_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEventActionsWithRawResponse:
        return self._with_raw_response


class EventActionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_action(
        self,
        *,
        body: V1EventActionsRequest | V1EventActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventActionResponse, CreateEventActionErrorBody]:
        """This operation creates an event action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/event-actions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EventActionsRequest | V1EventActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEventActionResponse],
            error_mapper=create_event_action_error_mapper,
            request_options=request_options,
        )

    def delete_event_action(
        self, event_action_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEventActionErrorBody]:
        """This operation deletes the event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/event-actions/{EventActionId}"),
            path_params=[param[str]("EventActionId", event_action_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_event_action_error_mapper,
            request_options=request_options,
        )

    def get_event_action(
        self, event_action_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventActionResponse, GetEventActionErrorBody]:
        """This operation retrieves information about an event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/event-actions/{EventActionId}"),
            path_params=[param[str]("EventActionId", event_action_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEventActionResponse],
            error_mapper=get_event_action_error_mapper,
            request_options=request_options,
        )

    def list_event_actions(
        self,
        *,
        event_source_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventActionsResponse, ListEventActionsErrorBody]:
        """This operation lists your event actions.

        Args:
            event_source_id: The unique identifier for the event source.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/event-actions"),
            query_params=[
                param[str | None]("eventSourceId", event_source_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventActionsResponse],
            error_mapper=list_event_actions_error_mapper,
            request_options=request_options,
        )

    def update_event_action(
        self,
        event_action_id: str,
        *,
        body: V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEventActionResponse, UpdateEventActionErrorBody]:
        """This operation updates the event action.

        Args:
            event_action_id: The unique identifier for the event action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/event-actions/{EventActionId}"),
            path_params=[param[str]("EventActionId", event_action_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEventActionResponse],
            error_mapper=update_event_action_error_mapper,
            request_options=request_options,
        )


class AsyncEventActionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_action(
        self,
        *,
        body: V1EventActionsRequest | V1EventActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventActionResponse, CreateEventActionErrorBody]:
        """This operation creates an event action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/event-actions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EventActionsRequest | V1EventActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEventActionResponse],
            error_mapper=create_event_action_error_mapper,
            request_options=request_options,
        )

    async def delete_event_action(
        self, event_action_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEventActionErrorBody]:
        """This operation deletes the event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/event-actions/{EventActionId}"),
            path_params=[param[str]("EventActionId", event_action_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_event_action_error_mapper,
            request_options=request_options,
        )

    async def get_event_action(
        self, event_action_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventActionResponse, GetEventActionErrorBody]:
        """This operation retrieves information about an event action.

        Args:
            event_action_id: The unique identifier for the event action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/event-actions/{EventActionId}"),
            path_params=[param[str]("EventActionId", event_action_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEventActionResponse],
            error_mapper=get_event_action_error_mapper,
            request_options=request_options,
        )

    async def list_event_actions(
        self,
        *,
        event_source_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventActionsResponse, ListEventActionsErrorBody]:
        """This operation lists your event actions.

        Args:
            event_source_id: The unique identifier for the event source.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/event-actions"),
            query_params=[
                param[str | None]("eventSourceId", event_source_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventActionsResponse],
            error_mapper=list_event_actions_error_mapper,
            request_options=request_options,
        )

    async def update_event_action(
        self,
        event_action_id: str,
        *,
        body: V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEventActionResponse, UpdateEventActionErrorBody]:
        """This operation updates the event action.

        Args:
            event_action_id: The unique identifier for the event action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/event-actions/{EventActionId}"),
            path_params=[param[str]("EventActionId", event_action_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEventActionResponse],
            error_mapper=update_event_action_error_mapper,
            request_options=request_options,
        )
