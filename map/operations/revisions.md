<!-- Generated file — do not edit; regenerated with the SDK. -->

# Revisions — operations

Accessor: `client.revisions` · Source: `amazon_data_exchange/apis/revisions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.revisions.create_revision

- **Route**: `POST /v1/data-sets/{DataSetId}/revisions`
- **Auth**: `sigv4`
- **Signature**: `def create_revision(data_set_id: str, *, body: V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`
- **Params**: `data_set_id` — path `DataSetId` · `body` — JSON body
- **Returns (parsed)**: `CreateRevisionResponse`
- **Returns (raw)**: `ApiResult[CreateRevisionResponse, CreateRevisionErrorBody]`
- **Error**: `CreateRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsRevisionsRequest` | `amazon_data_exchange/models/v1_data_sets_revisions_request.py` |
| `V1DataSetsRevisionsRequestDict` | `amazon_data_exchange/models/v1_data_sets_revisions_request.py` |
| `CreateRevisionResponse` | `amazon_data_exchange/models/create_revision_response.py` |
| `CreateRevisionErrorBody` | `amazon_data_exchange/errors/create_revision_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.revisions.delete_revision

- **Route**: `DELETE /v1/data-sets/{DataSetId}/revisions/{RevisionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_revision(data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`, `revision_id`
- **Params**: `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRevisionErrorBody]`
- **Error**: `DeleteRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRevisionErrorBody` | `amazon_data_exchange/errors/delete_revision_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.revisions.get_revision

- **Route**: `GET /v1/data-sets/{DataSetId}/revisions/{RevisionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_revision(data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`, `revision_id`
- **Params**: `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId`
- **Returns (parsed)**: `GetRevisionResponse`
- **Returns (raw)**: `ApiResult[GetRevisionResponse, GetRevisionErrorBody]`
- **Error**: `GetRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRevisionResponse` | `amazon_data_exchange/models/get_revision_response.py` |
| `GetRevisionErrorBody` | `amazon_data_exchange/errors/get_revision_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.revisions.list_data_set_revisions

- **Route**: `GET /v1/data-sets/{DataSetId}/revisions`
- **Auth**: `sigv4`
- **Signature**: `def list_data_set_revisions(data_set_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`
- **Params**: `data_set_id` — path `DataSetId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDataSetRevisionsResponse`
- **Returns (raw)**: `ApiResult[ListDataSetRevisionsResponse, ListDataSetRevisionsErrorBody]`
- **Error**: `ListDataSetRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataSetRevisionsResponse` | `amazon_data_exchange/models/list_data_set_revisions_response.py` |
| `ListDataSetRevisionsErrorBody` | `amazon_data_exchange/errors/list_data_set_revisions_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.revisions.update_revision

- **Route**: `PATCH /v1/data-sets/{DataSetId}/revisions/{RevisionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_revision(data_set_id: str, revision_id: str, *, body: V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`, `revision_id`
- **Params**: `data_set_id` — path `DataSetId` · `revision_id` — path `RevisionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRevisionResponse`
- **Returns (raw)**: `ApiResult[UpdateRevisionResponse, UpdateRevisionErrorBody]`
- **Error**: `UpdateRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsRevisionsRequestUpdateRevision` | `amazon_data_exchange/models/v1_data_sets_revisions_request_update_revision.py` |
| `V1DataSetsRevisionsRequestUpdateRevisionDict` | `amazon_data_exchange/models/v1_data_sets_revisions_request_update_revision.py` |
| `UpdateRevisionResponse` | `amazon_data_exchange/models/update_revision_response.py` |
| `UpdateRevisionErrorBody` | `amazon_data_exchange/errors/update_revision_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

