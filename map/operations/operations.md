<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_data_exchange/apis/operations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.accept_data_grant

- **Route**: `POST /v1/data-grants/{DataGrantArn}/accept`
- **Auth**: `sigv4`
- **Signature**: `def accept_data_grant(data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_grant_arn`
- **Params**: `data_grant_arn` — path `DataGrantArn`
- **Returns (parsed)**: `AcceptDataGrantResponse`
- **Returns (raw)**: `ApiResult[AcceptDataGrantResponse, AcceptDataGrantErrorBody]`
- **Error**: `AcceptDataGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AcceptDataGrantResponse` | `amazon_data_exchange/models/accept_data_grant_response.py` |
| `AcceptDataGrantErrorBody` | `amazon_data_exchange/errors/accept_data_grant_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.operations.get_received_data_grant

- **Route**: `GET /v1/received-data-grants/{DataGrantArn}`
- **Auth**: `sigv4`
- **Signature**: `def get_received_data_grant(data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_grant_arn`
- **Params**: `data_grant_arn` — path `DataGrantArn`
- **Returns (parsed)**: `GetReceivedDataGrantResponse`
- **Returns (raw)**: `ApiResult[GetReceivedDataGrantResponse, GetReceivedDataGrantErrorBody]`
- **Error**: `GetReceivedDataGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReceivedDataGrantResponse` | `amazon_data_exchange/models/get_received_data_grant_response.py` |
| `GetReceivedDataGrantErrorBody` | `amazon_data_exchange/errors/get_received_data_grant_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.operations.list_received_data_grants

- **Route**: `GET /v1/received-data-grants`
- **Auth**: `sigv4`
- **Signature**: `def list_received_data_grants(*, max_results: int | None = None, next_token: str | None = None, acceptance_state: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `acceptance_state` — query `acceptanceState`
- **Returns (parsed)**: `ListReceivedDataGrantsResponse`
- **Returns (raw)**: `ApiResult[ListReceivedDataGrantsResponse, ListReceivedDataGrantsErrorBody]`
- **Error**: `ListReceivedDataGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListReceivedDataGrantsResponse` | `amazon_data_exchange/models/list_received_data_grants_response.py` |
| `ListReceivedDataGrantsErrorBody` | `amazon_data_exchange/errors/list_received_data_grants_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.operations.revoke_revision

- **Route**: `POST /v1/data-sets/{DataSetId}/revisions/{RevisionId}/revoke`
- **Auth**: `sigv4`
- **Signature**: `def revoke_revision(data_set_id: str, revision_id: str, *, body: V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`, `revision_id`
- **Params**: `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId` · `body` — JSON body
- **Returns (parsed)**: `RevokeRevisionResponse`
- **Returns (raw)**: `ApiResult[RevokeRevisionResponse, RevokeRevisionErrorBody]`
- **Error**: `RevokeRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsRevisionsRevokeRequest` | `amazon_data_exchange/models/v1_data_sets_revisions_revoke_request.py` |
| `V1DataSetsRevisionsRevokeRequestDict` | `amazon_data_exchange/models/v1_data_sets_revisions_revoke_request.py` |
| `RevokeRevisionResponse` | `amazon_data_exchange/models/revoke_revision_response.py` |
| `RevokeRevisionErrorBody` | `amazon_data_exchange/errors/revoke_revision_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.operations.send_api_asset

- **Route**: `POST /v1`
- **Auth**: `sigv4`
- **Signature**: `def send_api_asset(x_amzn_dataexchange_asset_id: str, x_amzn_dataexchange_data_set_id: str, x_amzn_dataexchange_revision_id: str, *, x_amzn_dataexchange_http_method: str | None = None, x_amzn_dataexchange_path: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_dataexchange_asset_id`, `x_amzn_dataexchange_data_set_id`, `x_amzn_dataexchange_revision_id`
- **Params**: `x_amzn_dataexchange_asset_id` — header `x-amzn-dataexchange-asset-id` · `x_amzn_dataexchange_data_set_id` — header `x-amzn-dataexchange-data-set-id` · `x_amzn_dataexchange_revision_id` — header `x-amzn-dataexchange-revision-id` · `x_amzn_dataexchange_http_method` — header `x-amzn-dataexchange-http-method` · `x_amzn_dataexchange_path` — header `x-amzn-dataexchange-path` · `body` — JSON body
- **Returns (parsed)**: `SendApiAssetResponse`
- **Returns (raw)**: `ApiResult[SendApiAssetResponse, SendApiAssetErrorBody]`
- **Error**: `SendApiAssetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SendApiAssetResponse` | `amazon_data_exchange/models/send_api_asset_response.py` |
| `SendApiAssetErrorBody` | `amazon_data_exchange/errors/send_api_asset_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.operations.send_data_set_notification

- **Route**: `POST /v1/data-sets/{DataSetId}/notification`
- **Auth**: `sigv4`
- **Signature**: `def send_data_set_notification(data_set_id: str, *, body: V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`
- **Params**: `data_set_id` — path `DataSetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SendDataSetNotificationErrorBody]`
- **Error**: `SendDataSetNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsNotificationRequest` | `amazon_data_exchange/models/v1_data_sets_notification_request.py` |
| `V1DataSetsNotificationRequestDict` | `amazon_data_exchange/models/v1_data_sets_notification_request.py` |
| `SendDataSetNotificationErrorBody` | `amazon_data_exchange/errors/send_data_set_notification_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

