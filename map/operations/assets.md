<!-- Generated file — do not edit; regenerated with the SDK. -->

# Assets — operations

Accessor: `client.assets` · Source: `amazon_data_exchange/apis/assets.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.assets.delete_asset

- **Route**: `DELETE /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_asset(asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `asset_id`, `data_set_id`, `revision_id`
- **Params**: `asset_id` — path `AssetId` · `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAssetErrorBody]`
- **Error**: `DeleteAssetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAssetErrorBody` | `amazon_data_exchange/errors/delete_asset_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.assets.get_asset

- **Route**: `GET /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_asset(asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `asset_id`, `data_set_id`, `revision_id`
- **Params**: `asset_id` — path `AssetId` · `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId`
- **Returns (parsed)**: `GetAssetResponse`
- **Returns (raw)**: `ApiResult[GetAssetResponse, GetAssetErrorBody]`
- **Error**: `GetAssetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssetResponse` | `amazon_data_exchange/models/get_asset_response.py` |
| `GetAssetErrorBody` | `amazon_data_exchange/errors/get_asset_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.assets.list_revision_assets

- **Route**: `GET /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets`
- **Auth**: `sigv4`
- **Signature**: `def list_revision_assets(data_set_id: str, revision_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`, `revision_id`
- **Params**: `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRevisionAssetsResponse`
- **Returns (raw)**: `ApiResult[ListRevisionAssetsResponse, ListRevisionAssetsErrorBody]`
- **Error**: `ListRevisionAssetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRevisionAssetsResponse` | `amazon_data_exchange/models/list_revision_assets_response.py` |
| `ListRevisionAssetsErrorBody` | `amazon_data_exchange/errors/list_revision_assets_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.assets.update_asset

- **Route**: `PATCH /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_asset(asset_id: str, data_set_id: str, revision_id: str, *, body: V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `asset_id`, `data_set_id`, `revision_id`
- **Params**: `asset_id` — path `AssetId` · `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssetResponse`
- **Returns (raw)**: `ApiResult[UpdateAssetResponse, UpdateAssetErrorBody]`
- **Error**: `UpdateAssetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsRevisionsAssetsAssetIdRequest` | `amazon_data_exchange/models/v1_data_sets_revisions_assets_asset_id_request.py` |
| `V1DataSetsRevisionsAssetsAssetIdRequestDict` | `amazon_data_exchange/models/v1_data_sets_revisions_assets_asset_id_request.py` |
| `UpdateAssetResponse` | `amazon_data_exchange/models/update_asset_response.py` |
| `UpdateAssetErrorBody` | `amazon_data_exchange/errors/update_asset_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

