<!-- Generated file — do not edit; regenerated with the SDK. -->

# Datasets — operations

Accessor: `client.datasets` · Source: `amazon_data_exchange/apis/datasets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.datasets.create_data_set

- **Route**: `POST /v1/data-sets`
- **Auth**: `sigv4`
- **Signature**: `def create_data_set(*, body: V1DataSetsRequest | V1DataSetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDataSetResponse`
- **Returns (raw)**: `ApiResult[CreateDataSetResponse, CreateDataSetErrorBody]`
- **Error**: `CreateDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceLimitExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsRequest` | `amazon_data_exchange/models/v1_data_sets_request.py` |
| `V1DataSetsRequestDict` | `amazon_data_exchange/models/v1_data_sets_request.py` |
| `CreateDataSetResponse` | `amazon_data_exchange/models/create_data_set_response.py` |
| `CreateDataSetErrorBody` | `amazon_data_exchange/errors/create_data_set_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_data_exchange/models/service_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.datasets.delete_data_set

- **Route**: `DELETE /v1/data-sets/{DataSetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_set(data_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`
- **Params**: `data_set_id` — path `DataSetId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDataSetErrorBody]`
- **Error**: `DeleteDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataSetErrorBody` | `amazon_data_exchange/errors/delete_data_set_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.datasets.get_data_set

- **Route**: `GET /v1/data-sets/{DataSetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_set(data_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`
- **Params**: `data_set_id` — path `DataSetId`
- **Returns (parsed)**: `GetDataSetResponse`
- **Returns (raw)**: `ApiResult[GetDataSetResponse, GetDataSetErrorBody]`
- **Error**: `GetDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSetResponse` | `amazon_data_exchange/models/get_data_set_response.py` |
| `GetDataSetErrorBody` | `amazon_data_exchange/errors/get_data_set_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.datasets.list_data_sets

- **Route**: `GET /v1/data-sets`
- **Auth**: `sigv4`
- **Signature**: `def list_data_sets(*, max_results: int | None = None, next_token: str | None = None, origin: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `origin` — query
- **Returns (parsed)**: `ListDataSetsResponse`
- **Returns (raw)**: `ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]`
- **Error**: `ListDataSetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataSetsResponse` | `amazon_data_exchange/models/list_data_sets_response.py` |
| `ListDataSetsErrorBody` | `amazon_data_exchange/errors/list_data_sets_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.datasets.update_data_set

- **Route**: `PATCH /v1/data-sets/{DataSetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_data_set(data_set_id: str, *, body: V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_set_id`
- **Params**: `data_set_id` — path `DataSetId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataSetResponse`
- **Returns (raw)**: `ApiResult[UpdateDataSetResponse, UpdateDataSetErrorBody]`
- **Error**: `UpdateDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataSetsRequestUpdateDataSet` | `amazon_data_exchange/models/v1_data_sets_request_update_data_set.py` |
| `V1DataSetsRequestUpdateDataSetDict` | `amazon_data_exchange/models/v1_data_sets_request_update_data_set.py` |
| `UpdateDataSetResponse` | `amazon_data_exchange/models/update_data_set_response.py` |
| `UpdateDataSetErrorBody` | `amazon_data_exchange/errors/update_data_set_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

