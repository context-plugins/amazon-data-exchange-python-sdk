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
from ..errors.accept_data_grant_error import AcceptDataGrantErrorBody, accept_data_grant_error_mapper
from ..errors.get_received_data_grant_error import GetReceivedDataGrantErrorBody, get_received_data_grant_error_mapper
from ..errors.list_received_data_grants_error import (
    ListReceivedDataGrantsErrorBody,
    list_received_data_grants_error_mapper,
)
from ..errors.revoke_revision_error import RevokeRevisionErrorBody, revoke_revision_error_mapper
from ..errors.send_api_asset_error import SendApiAssetErrorBody, send_api_asset_error_mapper
from ..errors.send_data_set_notification_error import (
    SendDataSetNotificationErrorBody,
    send_data_set_notification_error_mapper,
)
from ..models.accept_data_grant_response import AcceptDataGrantResponse
from ..models.get_received_data_grant_response import GetReceivedDataGrantResponse
from ..models.list_received_data_grants_response import ListReceivedDataGrantsResponse
from ..models.revoke_revision_response import RevokeRevisionResponse
from ..models.send_api_asset_response import SendApiAssetResponse
from ..models.v1_data_sets_notification_request import V1DataSetsNotificationRequest, V1DataSetsNotificationRequestDict
from ..models.v1_data_sets_revisions_revoke_request import (
    V1DataSetsRevisionsRevokeRequest,
    V1DataSetsRevisionsRevokeRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def accept_data_grant(
        self, data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AcceptDataGrantResponse:
        """This operation accepts a data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.accept_data_grant(data_grant_arn, request_options=request_options))

    def get_received_data_grant(
        self, data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReceivedDataGrantResponse:
        """This operation returns information about a received data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_received_data_grant(data_grant_arn, request_options=request_options))

    def list_received_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        acceptance_state: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReceivedDataGrantsResponse:
        """This operation returns information about all received data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            acceptance_state: The acceptance state of the data grants to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_received_data_grants(
                max_results=max_results,
                next_token=next_token,
                acceptance_state=acceptance_state,
                request_options=request_options,
            ),
        )

    def revoke_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RevokeRevisionResponse:
        """This operation revokes subscribers' access to a revision.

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
            self._with_raw_response.revoke_revision(
                data_set_id, revision_id, body=body, request_options=request_options
            ),
        )

    def send_api_asset(
        self,
        x_amzn_dataexchange_asset_id: str,
        x_amzn_dataexchange_data_set_id: str,
        x_amzn_dataexchange_revision_id: str,
        *,
        x_amzn_dataexchange_http_method: str | None = None,
        x_amzn_dataexchange_path: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendApiAssetResponse:
        """This operation invokes an API Gateway API asset. The request is proxied to the provider’s API Gateway API.

        Args:
            x_amzn_dataexchange_asset_id: Asset ID value for the API request.
            x_amzn_dataexchange_data_set_id: Data set ID value for the API request.
            x_amzn_dataexchange_revision_id: Revision ID value for the API request.
            x_amzn_dataexchange_http_method: HTTP method value for the API request. Alternatively, you can use the
                appropriate verb in your request.
            x_amzn_dataexchange_path: URI path value for the API request. Alternatively, you can set the URI path
                directly by invoking /v1/{pathValue}.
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
            self._with_raw_response.send_api_asset(
                x_amzn_dataexchange_asset_id,
                x_amzn_dataexchange_data_set_id,
                x_amzn_dataexchange_revision_id,
                x_amzn_dataexchange_http_method=x_amzn_dataexchange_http_method,
                x_amzn_dataexchange_path=x_amzn_dataexchange_path,
                body=body,
                request_options=request_options,
            ),
        )

    def send_data_set_notification(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The type of event associated with the data set.

        Args:
            data_set_id: Affected data set of the notification.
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
            self._with_raw_response.send_data_set_notification(data_set_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def accept_data_grant(
        self, data_grant_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AcceptDataGrantResponse:
        """This operation accepts a data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.accept_data_grant(data_grant_arn, request_options=request_options))

    async def get_received_data_grant(
        self, data_grant_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReceivedDataGrantResponse:
        """This operation returns information about a received data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_received_data_grant(data_grant_arn, request_options=request_options)
        )

    async def list_received_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        acceptance_state: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReceivedDataGrantsResponse:
        """This operation returns information about all received data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            acceptance_state: The acceptance state of the data grants to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_received_data_grants(
                max_results=max_results,
                next_token=next_token,
                acceptance_state=acceptance_state,
                request_options=request_options,
            ),
        )

    async def revoke_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RevokeRevisionResponse:
        """This operation revokes subscribers' access to a revision.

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
            await self._with_raw_response.revoke_revision(
                data_set_id, revision_id, body=body, request_options=request_options
            ),
        )

    async def send_api_asset(
        self,
        x_amzn_dataexchange_asset_id: str,
        x_amzn_dataexchange_data_set_id: str,
        x_amzn_dataexchange_revision_id: str,
        *,
        x_amzn_dataexchange_http_method: str | None = None,
        x_amzn_dataexchange_path: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendApiAssetResponse:
        """This operation invokes an API Gateway API asset. The request is proxied to the provider’s API Gateway API.

        Args:
            x_amzn_dataexchange_asset_id: Asset ID value for the API request.
            x_amzn_dataexchange_data_set_id: Data set ID value for the API request.
            x_amzn_dataexchange_revision_id: Revision ID value for the API request.
            x_amzn_dataexchange_http_method: HTTP method value for the API request. Alternatively, you can use the
                appropriate verb in your request.
            x_amzn_dataexchange_path: URI path value for the API request. Alternatively, you can set the URI path
                directly by invoking /v1/{pathValue}.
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
            await self._with_raw_response.send_api_asset(
                x_amzn_dataexchange_asset_id,
                x_amzn_dataexchange_data_set_id,
                x_amzn_dataexchange_revision_id,
                x_amzn_dataexchange_http_method=x_amzn_dataexchange_http_method,
                x_amzn_dataexchange_path=x_amzn_dataexchange_path,
                body=body,
                request_options=request_options,
            ),
        )

    async def send_data_set_notification(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The type of event associated with the data set.

        Args:
            data_set_id: Affected data set of the notification.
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
            await self._with_raw_response.send_data_set_notification(
                data_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_data_grant(
        self, data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptDataGrantResponse, AcceptDataGrantErrorBody]:
        """This operation accepts a data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-grants/{DataGrantArn}/accept"),
            path_params=[param[str]("DataGrantArn", data_grant_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptDataGrantResponse],
            error_mapper=accept_data_grant_error_mapper,
            request_options=request_options,
        )

    def get_received_data_grant(
        self, data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReceivedDataGrantResponse, GetReceivedDataGrantErrorBody]:
        """This operation returns information about a received data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/received-data-grants/{DataGrantArn}"),
            path_params=[param[str]("DataGrantArn", data_grant_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReceivedDataGrantResponse],
            error_mapper=get_received_data_grant_error_mapper,
            request_options=request_options,
        )

    def list_received_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        acceptance_state: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReceivedDataGrantsResponse, ListReceivedDataGrantsErrorBody]:
        """This operation returns information about all received data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            acceptance_state: The acceptance state of the data grants to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/received-data-grants"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[list[str] | None]("acceptanceState", acceptance_state),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReceivedDataGrantsResponse],
            error_mapper=list_received_data_grants_error_mapper,
            request_options=request_options,
        )

    def revoke_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RevokeRevisionResponse, RevokeRevisionErrorBody]:
        """This operation revokes subscribers' access to a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/revoke"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RevokeRevisionResponse],
            error_mapper=revoke_revision_error_mapper,
            request_options=request_options,
        )

    def send_api_asset(
        self,
        x_amzn_dataexchange_asset_id: str,
        x_amzn_dataexchange_data_set_id: str,
        x_amzn_dataexchange_revision_id: str,
        *,
        x_amzn_dataexchange_http_method: str | None = None,
        x_amzn_dataexchange_path: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendApiAssetResponse, SendApiAssetErrorBody]:
        """This operation invokes an API Gateway API asset. The request is proxied to the provider’s API Gateway API.

        Args:
            x_amzn_dataexchange_asset_id: Asset ID value for the API request.
            x_amzn_dataexchange_data_set_id: Data set ID value for the API request.
            x_amzn_dataexchange_revision_id: Revision ID value for the API request.
            x_amzn_dataexchange_http_method: HTTP method value for the API request. Alternatively, you can use the
                appropriate verb in your request.
            x_amzn_dataexchange_path: URI path value for the API request. Alternatively, you can set the URI path
                directly by invoking /v1/{pathValue}.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1"),
            headers=[
                param[str]("x-amzn-dataexchange-asset-id", x_amzn_dataexchange_asset_id),
                param[str]("x-amzn-dataexchange-data-set-id", x_amzn_dataexchange_data_set_id),
                param[str]("x-amzn-dataexchange-revision-id", x_amzn_dataexchange_revision_id),
                param[str | None]("x-amzn-dataexchange-http-method", x_amzn_dataexchange_http_method),
                param[str | None]("x-amzn-dataexchange-path", x_amzn_dataexchange_path),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendApiAssetResponse],
            error_mapper=send_api_asset_error_mapper,
            request_options=request_options,
        )

    def send_data_set_notification(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendDataSetNotificationErrorBody]:
        """The type of event associated with the data set.

        Args:
            data_set_id: Affected data set of the notification.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/notification"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=send_data_set_notification_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_data_grant(
        self, data_grant_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptDataGrantResponse, AcceptDataGrantErrorBody]:
        """This operation accepts a data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-grants/{DataGrantArn}/accept"),
            path_params=[param[str]("DataGrantArn", data_grant_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptDataGrantResponse],
            error_mapper=accept_data_grant_error_mapper,
            request_options=request_options,
        )

    async def get_received_data_grant(
        self, data_grant_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReceivedDataGrantResponse, GetReceivedDataGrantErrorBody]:
        """This operation returns information about a received data grant.

        Args:
            data_grant_arn: The Amazon Resource Name (ARN) of the data grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/received-data-grants/{DataGrantArn}"),
            path_params=[param[str]("DataGrantArn", data_grant_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReceivedDataGrantResponse],
            error_mapper=get_received_data_grant_error_mapper,
            request_options=request_options,
        )

    async def list_received_data_grants(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        acceptance_state: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReceivedDataGrantsResponse, ListReceivedDataGrantsErrorBody]:
        """This operation returns information about all received data grants.

        Args:
            max_results: The maximum number of results to be included in the next page.
            next_token: The pagination token used to retrieve the next page of results for this operation.
            acceptance_state: The acceptance state of the data grants to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/received-data-grants"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[list[str] | None]("acceptanceState", acceptance_state),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReceivedDataGrantsResponse],
            error_mapper=list_received_data_grants_error_mapper,
            request_options=request_options,
        )

    async def revoke_revision(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RevokeRevisionResponse, RevokeRevisionErrorBody]:
        """This operation revokes subscribers' access to a revision.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/revoke"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RevokeRevisionResponse],
            error_mapper=revoke_revision_error_mapper,
            request_options=request_options,
        )

    async def send_api_asset(
        self,
        x_amzn_dataexchange_asset_id: str,
        x_amzn_dataexchange_data_set_id: str,
        x_amzn_dataexchange_revision_id: str,
        *,
        x_amzn_dataexchange_http_method: str | None = None,
        x_amzn_dataexchange_path: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendApiAssetResponse, SendApiAssetErrorBody]:
        """This operation invokes an API Gateway API asset. The request is proxied to the provider’s API Gateway API.

        Args:
            x_amzn_dataexchange_asset_id: Asset ID value for the API request.
            x_amzn_dataexchange_data_set_id: Data set ID value for the API request.
            x_amzn_dataexchange_revision_id: Revision ID value for the API request.
            x_amzn_dataexchange_http_method: HTTP method value for the API request. Alternatively, you can use the
                appropriate verb in your request.
            x_amzn_dataexchange_path: URI path value for the API request. Alternatively, you can set the URI path
                directly by invoking /v1/{pathValue}.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1"),
            headers=[
                param[str]("x-amzn-dataexchange-asset-id", x_amzn_dataexchange_asset_id),
                param[str]("x-amzn-dataexchange-data-set-id", x_amzn_dataexchange_data_set_id),
                param[str]("x-amzn-dataexchange-revision-id", x_amzn_dataexchange_revision_id),
                param[str | None]("x-amzn-dataexchange-http-method", x_amzn_dataexchange_http_method),
                param[str | None]("x-amzn-dataexchange-path", x_amzn_dataexchange_path),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendApiAssetResponse],
            error_mapper=send_api_asset_error_mapper,
            request_options=request_options,
        )

    async def send_data_set_notification(
        self,
        data_set_id: str,
        *,
        body: V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendDataSetNotificationErrorBody]:
        """The type of event associated with the data set.

        Args:
            data_set_id: Affected data set of the notification.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/notification"),
            path_params=[param[str]("DataSetId", data_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=send_data_set_notification_error_mapper,
            request_options=request_options,
        )
