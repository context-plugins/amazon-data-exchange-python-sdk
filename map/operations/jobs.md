<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_data_exchange/apis/jobs.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.cancel_job

- **Route**: `DELETE /v1/jobs/{JobId}`
- **Auth**: `sigv4`
- **Signature**: `def cancel_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `JobId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CancelJobErrorBody]`
- **Error**: `CancelJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelJobErrorBody` | `amazon_data_exchange/errors/cancel_job_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.jobs.create_job

- **Route**: `POST /v1/jobs`
- **Auth**: `sigv4`
- **Signature**: `def create_job(*, body: V1JobsRequest | V1JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateJobResponse`
- **Returns (raw)**: `ApiResult[CreateJobResponse, CreateJobErrorBody]`
- **Error**: `CreateJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1JobsRequest` | `amazon_data_exchange/models/v1_jobs_request.py` |
| `V1JobsRequestDict` | `amazon_data_exchange/models/v1_jobs_request.py` |
| `CreateJobResponse` | `amazon_data_exchange/models/create_job_response.py` |
| `CreateJobErrorBody` | `amazon_data_exchange/errors/create_job_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.jobs.get_job

- **Route**: `GET /v1/jobs/{JobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `JobId`
- **Returns (parsed)**: `GetJobResponse`
- **Returns (raw)**: `ApiResult[GetJobResponse, GetJobErrorBody]`
- **Error**: `GetJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobResponse` | `amazon_data_exchange/models/get_job_response.py` |
| `GetJobErrorBody` | `amazon_data_exchange/errors/get_job_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.jobs.list_jobs

- **Route**: `GET /v1/jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_jobs(*, data_set_id: str | None = None, max_results: int | None = None, next_token: str | None = None, revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `data_set_id` — query `dataSetId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `revision_id` — query `revisionId`
- **Returns (parsed)**: `ListJobsResponse`
- **Returns (raw)**: `ApiResult[ListJobsResponse, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobsResponse` | `amazon_data_exchange/models/list_jobs_response.py` |
| `ListJobsErrorBody` | `amazon_data_exchange/errors/list_jobs_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.jobs.start_job

- **Route**: `PATCH /v1/jobs/{JobId}`
- **Auth**: `sigv4`
- **Signature**: `def start_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `JobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartJobErrorBody]`
- **Error**: `StartJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartJobErrorBody` | `amazon_data_exchange/errors/start_job_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_data_exchange/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

