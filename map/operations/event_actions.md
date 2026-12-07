<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventActions — operations

Accessor: `client.event_actions` · Source: `amazon_data_exchange/apis/event_actions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_actions.create_event_action

- **Route**: `POST /v1/event-actions`
- **Auth**: `sigv4`
- **Signature**: `def create_event_action(*, body: V1EventActionsRequest | V1EventActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateEventActionResponse`
- **Returns (raw)**: `ApiResult[CreateEventActionResponse, CreateEventActionErrorBody]`
- **Error**: `CreateEventActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceLimitExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EventActionsRequest` | `amazon_data_exchange/models/v1_event_actions_request.py` |
| `V1EventActionsRequestDict` | `amazon_data_exchange/models/v1_event_actions_request.py` |
| `CreateEventActionResponse` | `amazon_data_exchange/models/create_event_action_response.py` |
| `CreateEventActionErrorBody` | `amazon_data_exchange/errors/create_event_action_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_data_exchange/models/service_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.event_actions.delete_event_action

- **Route**: `DELETE /v1/event-actions/{EventActionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_event_action(event_action_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_action_id`
- **Params**: `event_action_id` — path `EventActionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteEventActionErrorBody]`
- **Error**: `DeleteEventActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEventActionErrorBody` | `amazon_data_exchange/errors/delete_event_action_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.event_actions.get_event_action

- **Route**: `GET /v1/event-actions/{EventActionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_event_action(event_action_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_action_id`
- **Params**: `event_action_id` — path `EventActionId`
- **Returns (parsed)**: `GetEventActionResponse`
- **Returns (raw)**: `ApiResult[GetEventActionResponse, GetEventActionErrorBody]`
- **Error**: `GetEventActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventActionResponse` | `amazon_data_exchange/models/get_event_action_response.py` |
| `GetEventActionErrorBody` | `amazon_data_exchange/errors/get_event_action_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.event_actions.list_event_actions

- **Route**: `GET /v1/event-actions`
- **Auth**: `sigv4`
- **Signature**: `def list_event_actions(*, event_source_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `event_source_id` — query `eventSourceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEventActionsResponse`
- **Returns (raw)**: `ApiResult[ListEventActionsResponse, ListEventActionsErrorBody]`
- **Error**: `ListEventActionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEventActionsResponse` | `amazon_data_exchange/models/list_event_actions_response.py` |
| `ListEventActionsErrorBody` | `amazon_data_exchange/errors/list_event_actions_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

### client.event_actions.update_event_action

- **Route**: `PATCH /v1/event-actions/{EventActionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_event_action(event_action_id: str, *, body: V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_action_id`
- **Params**: `event_action_id` — path `EventActionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateEventActionResponse`
- **Returns (raw)**: `ApiResult[UpdateEventActionResponse, UpdateEventActionErrorBody]`
- **Error**: `UpdateEventActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EventActionsRequestUpdateEventAction` | `amazon_data_exchange/models/v1_event_actions_request_update_event_action.py` |
| `V1EventActionsRequestUpdateEventActionDict` | `amazon_data_exchange/models/v1_event_actions_request_update_event_action.py` |
| `UpdateEventActionResponse` | `amazon_data_exchange/models/update_event_action_response.py` |
| `UpdateEventActionErrorBody` | `amazon_data_exchange/errors/update_event_action_error.py` |
| `ValidationException` | `amazon_data_exchange/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_data_exchange/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_data_exchange/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_data_exchange/models/throttling_exception.py` |
| `InternalServerException` | `amazon_data_exchange/models/internal_server_exception.py` |

