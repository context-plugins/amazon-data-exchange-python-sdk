<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_data_exchange/apis/tags.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_data_exchange/models/list_tags_for_resource_response.py` |

### client.tags.tag_resource

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_data_exchange/models/tags_request.py` |
| `TagsRequestDict` | `amazon_data_exchange/models/tags_request.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RawError]`
- **Error**: `RawError` — **Case B**

