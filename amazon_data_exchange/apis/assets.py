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
from ..errors.delete_asset_error import DeleteAssetErrorBody, delete_asset_error_mapper
from ..errors.get_asset_error import GetAssetErrorBody, get_asset_error_mapper
from ..errors.list_revision_assets_error import ListRevisionAssetsErrorBody, list_revision_assets_error_mapper
from ..errors.update_asset_error import UpdateAssetErrorBody, update_asset_error_mapper
from ..models.get_asset_response import GetAssetResponse
from ..models.list_revision_assets_response import ListRevisionAssetsResponse
from ..models.update_asset_response import UpdateAssetResponse
from ..models.v1_data_sets_revisions_assets_asset_id_request import (
    V1DataSetsRevisionsAssetsAssetIdRequest,
    V1DataSetsRevisionsAssetsAssetIdRequestDict,
)
from ..server.server import Server


class Assets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssetsWithRawResponse(client, server, auth)

    def delete_asset(
        self, asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """This operation deletes an asset.

        Args:
            asset_id: The unique identifier for an asset.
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
            self._with_raw_response.delete_asset(asset_id, data_set_id, revision_id, request_options=request_options)
        )

    def get_asset(
        self, asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAssetResponse:
        """This operation returns information about an asset.

        Args:
            asset_id: The unique identifier for an asset.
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
            self._with_raw_response.get_asset(asset_id, data_set_id, revision_id, request_options=request_options)
        )

    def list_revision_assets(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRevisionAssetsResponse:
        """This operation lists a revision's assets sorted alphabetically in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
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
            self._with_raw_response.list_revision_assets(
                data_set_id,
                revision_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssetResponse:
        """This operation updates an asset.

        Args:
            asset_id: The unique identifier for an asset.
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
            self._with_raw_response.update_asset(
                asset_id, data_set_id, revision_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AssetsWithRawResponse:
        return self._with_raw_response


class AsyncAssets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssetsWithRawResponse(client, server, auth)

    async def delete_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """This operation deletes an asset.

        Args:
            asset_id: The unique identifier for an asset.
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
            await self._with_raw_response.delete_asset(
                asset_id, data_set_id, revision_id, request_options=request_options
            ),
        )

    async def get_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAssetResponse:
        """This operation returns information about an asset.

        Args:
            asset_id: The unique identifier for an asset.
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
            await self._with_raw_response.get_asset(asset_id, data_set_id, revision_id, request_options=request_options)
        )

    async def list_revision_assets(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRevisionAssetsResponse:
        """This operation lists a revision's assets sorted alphabetically in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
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
            await self._with_raw_response.list_revision_assets(
                data_set_id,
                revision_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssetResponse:
        """This operation updates an asset.

        Args:
            asset_id: The unique identifier for an asset.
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
            await self._with_raw_response.update_asset(
                asset_id, data_set_id, revision_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssetsWithRawResponse:
        return self._with_raw_response


class AssetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_asset(
        self, asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAssetErrorBody]:
        """This operation deletes an asset.

        Args:
            asset_id: The unique identifier for an asset.
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}"),
            path_params=[
                param[str]("AssetId", asset_id),
                param[str]("DataSetId", data_set_id),
                param[str]("RevisionId", revision_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_asset_error_mapper,
            request_options=request_options,
        )

    def get_asset(
        self, asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssetResponse, GetAssetErrorBody]:
        """This operation returns information about an asset.

        Args:
            asset_id: The unique identifier for an asset.
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}"),
            path_params=[
                param[str]("AssetId", asset_id),
                param[str]("DataSetId", data_set_id),
                param[str]("RevisionId", revision_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssetResponse],
            error_mapper=get_asset_error_mapper,
            request_options=request_options,
        )

    def list_revision_assets(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRevisionAssetsResponse, ListRevisionAssetsErrorBody]:
        """This operation lists a revision's assets sorted alphabetically in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRevisionAssetsResponse],
            error_mapper=list_revision_assets_error_mapper,
            request_options=request_options,
        )

    def update_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssetResponse, UpdateAssetErrorBody]:
        """This operation updates an asset.

        Args:
            asset_id: The unique identifier for an asset.
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}"),
            path_params=[
                param[str]("AssetId", asset_id),
                param[str]("DataSetId", data_set_id),
                param[str]("RevisionId", revision_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssetResponse],
            error_mapper=update_asset_error_mapper,
            request_options=request_options,
        )


class AsyncAssetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAssetErrorBody]:
        """This operation deletes an asset.

        Args:
            asset_id: The unique identifier for an asset.
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}"),
            path_params=[
                param[str]("AssetId", asset_id),
                param[str]("DataSetId", data_set_id),
                param[str]("RevisionId", revision_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_asset_error_mapper,
            request_options=request_options,
        )

    async def get_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetResponse, GetAssetErrorBody]:
        """This operation returns information about an asset.

        Args:
            asset_id: The unique identifier for an asset.
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}"),
            path_params=[
                param[str]("AssetId", asset_id),
                param[str]("DataSetId", data_set_id),
                param[str]("RevisionId", revision_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssetResponse],
            error_mapper=get_asset_error_mapper,
            request_options=request_options,
        )

    async def list_revision_assets(
        self,
        data_set_id: str,
        revision_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRevisionAssetsResponse, ListRevisionAssetsErrorBody]:
        """This operation lists a revision's assets sorted alphabetically in descending order.

        Args:
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            max_results: The maximum number of results returned by a single call.
            next_token: The token value retrieved from a previous call to access the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets"),
            path_params=[param[str]("DataSetId", data_set_id), param[str]("RevisionId", revision_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRevisionAssetsResponse],
            error_mapper=list_revision_assets_error_mapper,
            request_options=request_options,
        )

    async def update_asset(
        self,
        asset_id: str,
        data_set_id: str,
        revision_id: str,
        *,
        body: V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssetResponse, UpdateAssetErrorBody]:
        """This operation updates an asset.

        Args:
            asset_id: The unique identifier for an asset.
            data_set_id: The unique identifier for a data set.
            revision_id: The unique identifier for a revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}"),
            path_params=[
                param[str]("AssetId", asset_id),
                param[str]("DataSetId", data_set_id),
                param[str]("RevisionId", revision_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssetResponse],
            error_mapper=update_asset_error_mapper,
            request_options=request_options,
        )
