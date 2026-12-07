<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataGrants — operations

Accessor: `client.data_grants` · Source: `amazon_data_exchange/apis/data_grants.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_grants.create_data_grant

- **Route**: `POST /v1/data-grants`
- **Auth**: `sigv4`
- **Signature**: `def create_data_grant(*, body: V1DataGrantsRequest | V1DataGrantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDataGrantResponse`
- **Returns (raw)**: `ApiResult[CreateDataGrantResponse, CreateDataGrantErrorBody]`
- **Error**: `CreateDataGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceLimitExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1DataGrantsRequest` | `amazon_data_exchange/models/v1_data_grants_request.py` |
| `V1DataGrantsRequestDict` | `amazon_data_exchange/models/v1_data_grants_request.py` |
| `CreateDataGrantResponse` | `amazon_data_exchange/models/create_data_grant_response.py` |
| `CreateDataGrantErrorBody` | `amazon_data_exchange/errors/create_data_grant_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_data_exchange/models/service_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.data_grants.delete_data_grant

- **Route**: `DELETE /v1/data-grants/{DataGrantId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_grant(data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_grant_id`
- **Params**: `data_grant_id` — path `DataGrantId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDataGrantErrorBody]`
- **Error**: `DeleteDataGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataGrantErrorBody` | `amazon_data_exchange/errors/delete_data_grant_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.data_grants.get_data_grant

- **Route**: `GET /v1/data-grants/{DataGrantId}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_grant(data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_grant_id`
- **Params**: `data_grant_id` — path `DataGrantId`
- **Returns (parsed)**: `GetDataGrantResponse`
- **Returns (raw)**: `ApiResult[GetDataGrantResponse, GetDataGrantErrorBody]`
- **Error**: `GetDataGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataGrantResponse` | `amazon_data_exchange/models/get_data_grant_response.py` |
| `GetDataGrantErrorBody` | `amazon_data_exchange/errors/get_data_grant_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.data_grants.list_data_grants

- **Route**: `GET /v1/data-grants`
- **Auth**: `sigv4`
- **Signature**: `def list_data_grants(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDataGrantsResponse`
- **Returns (raw)**: `ApiResult[ListDataGrantsResponse, ListDataGrantsErrorBody]`
- **Error**: `ListDataGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataGrantsResponse` | `amazon_data_exchange/models/list_data_grants_response.py` |
| `ListDataGrantsErrorBody` | `amazon_data_exchange/errors/list_data_grants_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

