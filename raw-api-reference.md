# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDataExchangeClient](amazon_data_exchange/client.py)

## Assets

> Source: [Assets](amazon_data_exchange/apis/assets.py)

<details>
<summary><code>def delete_asset(asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation deletes an asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.delete_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.delete_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>asset_id</code> | <code>str</code> | The unique identifier for an asset. |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [DeleteAssetErrorBody](amazon_data_exchange/errors/delete_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAssetErrorBody](amazon_data_exchange/errors/delete_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_asset(asset_id: str, data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAssetResponse, GetAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about an asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.get_asset("some example string", "some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.get_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>asset_id</code> | <code>str</code> | The unique identifier for an asset. |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetAssetResponse](amazon_data_exchange/models/get_asset_response.py), [GetAssetErrorBody](amazon_data_exchange/errors/get_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAssetResponse](amazon_data_exchange/models/get_asset_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAssetErrorBody](amazon_data_exchange/errors/get_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_revision_assets(data_set_id: str, revision_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRevisionAssetsResponse, ListRevisionAssetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists a revision's assets sorted alphabetically in descending order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.list_revision_assets("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRevisionAssetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRevisionAssetsErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.list_revision_assets("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRevisionAssetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRevisionAssetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results returned by a single call.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token value retrieved from a previous call to access the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListRevisionAssetsResponse](amazon_data_exchange/models/list_revision_assets_response.py), [ListRevisionAssetsErrorBody](amazon_data_exchange/errors/list_revision_assets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRevisionAssetsResponse](amazon_data_exchange/models/list_revision_assets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRevisionAssetsErrorBody](amazon_data_exchange/errors/list_revision_assets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_asset(asset_id: str, data_set_id: str, revision_id: str, *, body: V1DataSetsRevisionsAssetsAssetIdRequest | V1DataSetsRevisionsAssetsAssetIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAssetResponse, UpdateAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation updates an asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.update_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAssetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssetErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.update_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAssetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>asset_id</code> | <code>str</code> | The unique identifier for an asset. |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>body</code> | <code>[V1DataSetsRevisionsAssetsAssetIdRequest](amazon_data_exchange/models/v1_data_sets_revisions_assets_asset_id_request.py) \| [V1DataSetsRevisionsAssetsAssetIdRequestDict](amazon_data_exchange/models/v1_data_sets_revisions_assets_asset_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[UpdateAssetResponse](amazon_data_exchange/models/update_asset_response.py), [UpdateAssetErrorBody](amazon_data_exchange/errors/update_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAssetResponse](amazon_data_exchange/models/update_asset_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAssetErrorBody](amazon_data_exchange/errors/update_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataGrants

> Source: [DataGrants](amazon_data_exchange/apis/data_grants.py)

<details>
<summary><code>def create_data_grant(*, body: V1DataGrantsRequest | V1DataGrantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataGrantResponse, CreateDataGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation creates a data grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_grants.with_raw_response.create_data_grant()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataGrantErrorBody
```

**Async**

```python
result = await async_client.data_grants.with_raw_response.create_data_grant()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1DataGrantsRequest](amazon_data_exchange/models/v1_data_grants_request.py) \| [V1DataGrantsRequestDict](amazon_data_exchange/models/v1_data_grants_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[CreateDataGrantResponse](amazon_data_exchange/models/create_data_grant_response.py), [CreateDataGrantErrorBody](amazon_data_exchange/errors/create_data_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataGrantResponse](amazon_data_exchange/models/create_data_grant_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataGrantErrorBody](amazon_data_exchange/errors/create_data_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_data_exchange/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_grant(data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDataGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation deletes a data grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_grants.with_raw_response.delete_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataGrantErrorBody
```

**Async**

```python
result = await async_client.data_grants.with_raw_response.delete_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_grant_id</code> | <code>str</code> | The ID of the data grant to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [DeleteDataGrantErrorBody](amazon_data_exchange/errors/delete_data_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDataGrantErrorBody](amazon_data_exchange/errors/delete_data_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_grant(data_grant_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataGrantResponse, GetDataGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about a data grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_grants.with_raw_response.get_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataGrantErrorBody
```

**Async**

```python
result = await async_client.data_grants.with_raw_response.get_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_grant_id</code> | <code>str</code> | The ID of the data grant. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetDataGrantResponse](amazon_data_exchange/models/get_data_grant_response.py), [GetDataGrantErrorBody](amazon_data_exchange/errors/get_data_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataGrantResponse](amazon_data_exchange/models/get_data_grant_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataGrantErrorBody](amazon_data_exchange/errors/get_data_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_grants(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataGrantsResponse, ListDataGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about all data grants.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_grants.with_raw_response.list_data_grants()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataGrantsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataGrantsErrorBody
```

**Async**

```python
result = await async_client.data_grants.with_raw_response.list_data_grants()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataGrantsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be included in the next page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token used to retrieve the next page of results for this operation.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListDataGrantsResponse](amazon_data_exchange/models/list_data_grants_response.py), [ListDataGrantsErrorBody](amazon_data_exchange/errors/list_data_grants_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataGrantsResponse](amazon_data_exchange/models/list_data_grants_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataGrantsErrorBody](amazon_data_exchange/errors/list_data_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Datasets

> Source: [Datasets](amazon_data_exchange/apis/datasets.py)

<details>
<summary><code>def create_data_set(*, body: V1DataSetsRequest | V1DataSetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataSetResponse, CreateDataSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation creates a data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.create_data_set()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSetErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.create_data_set()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1DataSetsRequest](amazon_data_exchange/models/v1_data_sets_request.py) \| [V1DataSetsRequestDict](amazon_data_exchange/models/v1_data_sets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[CreateDataSetResponse](amazon_data_exchange/models/create_data_set_response.py), [CreateDataSetErrorBody](amazon_data_exchange/errors/create_data_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataSetResponse](amazon_data_exchange/models/create_data_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataSetErrorBody](amazon_data_exchange/errors/create_data_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_data_exchange/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_set(data_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDataSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation deletes a data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.delete_data_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSetErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.delete_data_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [DeleteDataSetErrorBody](amazon_data_exchange/errors/delete_data_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDataSetErrorBody](amazon_data_exchange/errors/delete_data_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_set(data_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSetResponse, GetDataSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about a data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.get_data_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.get_data_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetDataSetResponse](amazon_data_exchange/models/get_data_set_response.py), [GetDataSetErrorBody](amazon_data_exchange/errors/get_data_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSetResponse](amazon_data_exchange/models/get_data_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSetErrorBody](amazon_data_exchange/errors/get_data_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_sets(*, max_results: int | None = None, next_token: str | None = None, origin: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists your data sets. When listing by origin OWNED, results are sorted by CreatedAt in descending order. When listing by origin ENTITLED, there is no order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.list_data_sets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetsErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.list_data_sets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results returned by a single call.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token value retrieved from a previous call to access the next page of results.<br>**Default**: <code>None</code> |
| <code>origin</code> | <code>str \| None</code> | A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers).<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListDataSetsResponse](amazon_data_exchange/models/list_data_sets_response.py), [ListDataSetsErrorBody](amazon_data_exchange/errors/list_data_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSetsResponse](amazon_data_exchange/models/list_data_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSetsErrorBody](amazon_data_exchange/errors/list_data_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_data_set(data_set_id: str, *, body: V1DataSetsRequestUpdateDataSet | V1DataSetsRequestUpdateDataSetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDataSetResponse, UpdateDataSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation updates a data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.update_data_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDataSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSetErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.update_data_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDataSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>body</code> | <code>[V1DataSetsRequestUpdateDataSet](amazon_data_exchange/models/v1_data_sets_request_update_data_set.py) \| [V1DataSetsRequestUpdateDataSetDict](amazon_data_exchange/models/v1_data_sets_request_update_data_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[UpdateDataSetResponse](amazon_data_exchange/models/update_data_set_response.py), [UpdateDataSetErrorBody](amazon_data_exchange/errors/update_data_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDataSetResponse](amazon_data_exchange/models/update_data_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDataSetErrorBody](amazon_data_exchange/errors/update_data_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventActions

> Source: [EventActions](amazon_data_exchange/apis/event_actions.py)

<details>
<summary><code>def create_event_action(*, body: V1EventActionsRequest | V1EventActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEventActionResponse, CreateEventActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation creates an event action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_actions.with_raw_response.create_event_action()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEventActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventActionErrorBody
```

**Async**

```python
result = await async_client.event_actions.with_raw_response.create_event_action()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEventActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1EventActionsRequest](amazon_data_exchange/models/v1_event_actions_request.py) \| [V1EventActionsRequestDict](amazon_data_exchange/models/v1_event_actions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[CreateEventActionResponse](amazon_data_exchange/models/create_event_action_response.py), [CreateEventActionErrorBody](amazon_data_exchange/errors/create_event_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEventActionResponse](amazon_data_exchange/models/create_event_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEventActionErrorBody](amazon_data_exchange/errors/create_event_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_data_exchange/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_action(event_action_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteEventActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation deletes the event action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_actions.with_raw_response.delete_event_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventActionErrorBody
```

**Async**

```python
result = await async_client.event_actions.with_raw_response.delete_event_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_action_id</code> | <code>str</code> | The unique identifier for the event action. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [DeleteEventActionErrorBody](amazon_data_exchange/errors/delete_event_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEventActionErrorBody](amazon_data_exchange/errors/delete_event_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_action(event_action_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEventActionResponse, GetEventActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation retrieves information about an event action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_actions.with_raw_response.get_event_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEventActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventActionErrorBody
```

**Async**

```python
result = await async_client.event_actions.with_raw_response.get_event_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEventActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_action_id</code> | <code>str</code> | The unique identifier for the event action. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetEventActionResponse](amazon_data_exchange/models/get_event_action_response.py), [GetEventActionErrorBody](amazon_data_exchange/errors/get_event_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEventActionResponse](amazon_data_exchange/models/get_event_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEventActionErrorBody](amazon_data_exchange/errors/get_event_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_actions(*, event_source_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEventActionsResponse, ListEventActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists your event actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_actions.with_raw_response.list_event_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEventActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventActionsErrorBody
```

**Async**

```python
result = await async_client.event_actions.with_raw_response.list_event_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEventActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_source_id</code> | <code>str \| None</code> | The unique identifier for the event source.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results returned by a single call.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token value retrieved from a previous call to access the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListEventActionsResponse](amazon_data_exchange/models/list_event_actions_response.py), [ListEventActionsErrorBody](amazon_data_exchange/errors/list_event_actions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEventActionsResponse](amazon_data_exchange/models/list_event_actions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEventActionsErrorBody](amazon_data_exchange/errors/list_event_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_event_action(event_action_id: str, *, body: V1EventActionsRequestUpdateEventAction | V1EventActionsRequestUpdateEventActionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEventActionResponse, UpdateEventActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation updates the event action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_actions.with_raw_response.update_event_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEventActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventActionErrorBody
```

**Async**

```python
result = await async_client.event_actions.with_raw_response.update_event_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEventActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_action_id</code> | <code>str</code> | The unique identifier for the event action. |
| <code>body</code> | <code>[V1EventActionsRequestUpdateEventAction](amazon_data_exchange/models/v1_event_actions_request_update_event_action.py) \| [V1EventActionsRequestUpdateEventActionDict](amazon_data_exchange/models/v1_event_actions_request_update_event_action.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[UpdateEventActionResponse](amazon_data_exchange/models/update_event_action_response.py), [UpdateEventActionErrorBody](amazon_data_exchange/errors/update_event_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEventActionResponse](amazon_data_exchange/models/update_event_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEventActionErrorBody](amazon_data_exchange/errors/update_event_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_data_exchange/apis/jobs.py)

<details>
<summary><code>def cancel_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, CancelJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation cancels a job. Jobs can be cancelled only when they are in the WAITING state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.cancel_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.cancel_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier for a job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [CancelJobErrorBody](amazon_data_exchange/errors/cancel_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[CancelJobErrorBody](amazon_data_exchange/errors/cancel_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_job(*, body: V1JobsRequest | V1JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateJobResponse, CreateJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation creates a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.create_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.create_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1JobsRequest](amazon_data_exchange/models/v1_jobs_request.py) \| [V1JobsRequestDict](amazon_data_exchange/models/v1_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[CreateJobResponse](amazon_data_exchange/models/create_job_response.py), [CreateJobErrorBody](amazon_data_exchange/errors/create_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateJobResponse](amazon_data_exchange/models/create_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateJobErrorBody](amazon_data_exchange/errors/create_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetJobResponse, GetJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.get_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.get_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier for a job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetJobResponse](amazon_data_exchange/models/get_job_response.py), [GetJobErrorBody](amazon_data_exchange/errors/get_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetJobResponse](amazon_data_exchange/models/get_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetJobErrorBody](amazon_data_exchange/errors/get_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(*, data_set_id: str | None = None, max_results: int | None = None, next_token: str | None = None, revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobsResponse, ListJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists your jobs sorted by CreatedAt in descending order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.list_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.list_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str \| None</code> | The unique identifier for a data set.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results returned by a single call.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token value retrieved from a previous call to access the next page of results.<br>**Default**: <code>None</code> |
| <code>revision_id</code> | <code>str \| None</code> | The unique identifier for a revision.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListJobsResponse](amazon_data_exchange/models/list_jobs_response.py), [ListJobsErrorBody](amazon_data_exchange/errors/list_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobsResponse](amazon_data_exchange/models/list_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobsErrorBody](amazon_data_exchange/errors/list_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StartJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation starts a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.start_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.start_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier for a job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;dict&#91;str, Any&#93;, [StartJobErrorBody](amazon_data_exchange/errors/start_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StartJobErrorBody](amazon_data_exchange/errors/start_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_data_exchange/apis/operations.py)

<details>
<summary><code>def accept_data_grant(data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptDataGrantResponse, AcceptDataGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation accepts a data grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.accept_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptDataGrantErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.accept_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptDataGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_grant_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the data grant to accept. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[AcceptDataGrantResponse](amazon_data_exchange/models/accept_data_grant_response.py), [AcceptDataGrantErrorBody](amazon_data_exchange/errors/accept_data_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptDataGrantResponse](amazon_data_exchange/models/accept_data_grant_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptDataGrantErrorBody](amazon_data_exchange/errors/accept_data_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_received_data_grant(data_grant_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReceivedDataGrantResponse, GetReceivedDataGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about a received data grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_received_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReceivedDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReceivedDataGrantErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_received_data_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReceivedDataGrantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReceivedDataGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_grant_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the data grant. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetReceivedDataGrantResponse](amazon_data_exchange/models/get_received_data_grant_response.py), [GetReceivedDataGrantErrorBody](amazon_data_exchange/errors/get_received_data_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReceivedDataGrantResponse](amazon_data_exchange/models/get_received_data_grant_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReceivedDataGrantErrorBody](amazon_data_exchange/errors/get_received_data_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_received_data_grants(*, max_results: int | None = None, next_token: str | None = None, acceptance_state: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReceivedDataGrantsResponse, ListReceivedDataGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about all received data grants.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_received_data_grants()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReceivedDataGrantsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedDataGrantsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_received_data_grants()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReceivedDataGrantsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedDataGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be included in the next page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token used to retrieve the next page of results for this operation.<br>**Default**: <code>None</code> |
| <code>acceptance_state</code> | <code>list&#91;str&#93; \| None</code> | The acceptance state of the data grants to list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListReceivedDataGrantsResponse](amazon_data_exchange/models/list_received_data_grants_response.py), [ListReceivedDataGrantsErrorBody](amazon_data_exchange/errors/list_received_data_grants_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReceivedDataGrantsResponse](amazon_data_exchange/models/list_received_data_grants_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReceivedDataGrantsErrorBody](amazon_data_exchange/errors/list_received_data_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_revision(data_set_id: str, revision_id: str, *, body: V1DataSetsRevisionsRevokeRequest | V1DataSetsRevisionsRevokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RevokeRevisionResponse, RevokeRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation revokes subscribers' access to a revision.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.revoke_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RevokeRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeRevisionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.revoke_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RevokeRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>body</code> | <code>[V1DataSetsRevisionsRevokeRequest](amazon_data_exchange/models/v1_data_sets_revisions_revoke_request.py) \| [V1DataSetsRevisionsRevokeRequestDict](amazon_data_exchange/models/v1_data_sets_revisions_revoke_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[RevokeRevisionResponse](amazon_data_exchange/models/revoke_revision_response.py), [RevokeRevisionErrorBody](amazon_data_exchange/errors/revoke_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RevokeRevisionResponse](amazon_data_exchange/models/revoke_revision_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RevokeRevisionErrorBody](amazon_data_exchange/errors/revoke_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_api_asset(x_amzn_dataexchange_asset_id: str, x_amzn_dataexchange_data_set_id: str, x_amzn_dataexchange_revision_id: str, *, x_amzn_dataexchange_http_method: str | None = None, x_amzn_dataexchange_path: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SendApiAssetResponse, SendApiAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation invokes an API Gateway API asset. The request is proxied to the provider’s API Gateway API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_api_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendApiAssetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendApiAssetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_api_asset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendApiAssetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendApiAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_dataexchange_asset_id</code> | <code>str</code> | Asset ID value for the API request. |
| <code>x_amzn_dataexchange_data_set_id</code> | <code>str</code> | Data set ID value for the API request. |
| <code>x_amzn_dataexchange_revision_id</code> | <code>str</code> | Revision ID value for the API request. |
| <code>x_amzn_dataexchange_http_method</code> | <code>str \| None</code> | HTTP method value for the API request. Alternatively, you can use the appropriate verb in your request.<br>**Default**: <code>None</code> |
| <code>x_amzn_dataexchange_path</code> | <code>str \| None</code> | URI path value for the API request. Alternatively, you can set the URI path directly by invoking /v1/{pathValue}.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[SendApiAssetResponse](amazon_data_exchange/models/send_api_asset_response.py), [SendApiAssetErrorBody](amazon_data_exchange/errors/send_api_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SendApiAssetResponse](amazon_data_exchange/models/send_api_asset_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SendApiAssetErrorBody](amazon_data_exchange/errors/send_api_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_data_set_notification(data_set_id: str, *, body: V1DataSetsNotificationRequest | V1DataSetsNotificationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SendDataSetNotificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The type of event associated with the data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_data_set_notification("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendDataSetNotificationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_data_set_notification("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendDataSetNotificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | Affected data set of the notification. |
| <code>body</code> | <code>[V1DataSetsNotificationRequest](amazon_data_exchange/models/v1_data_sets_notification_request.py) \| [V1DataSetsNotificationRequestDict](amazon_data_exchange/models/v1_data_sets_notification_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;dict&#91;str, Any&#93;, [SendDataSetNotificationErrorBody](amazon_data_exchange/errors/send_data_set_notification_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[SendDataSetNotificationErrorBody](amazon_data_exchange/errors/send_data_set_notification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Revisions

> Source: [Revisions](amazon_data_exchange/apis/revisions.py)

<details>
<summary><code>def create_revision(data_set_id: str, *, body: V1DataSetsRevisionsRequest | V1DataSetsRevisionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRevisionResponse, CreateRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation creates a revision for a data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.create_revision("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRevisionErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.create_revision("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>body</code> | <code>[V1DataSetsRevisionsRequest](amazon_data_exchange/models/v1_data_sets_revisions_request.py) \| [V1DataSetsRevisionsRequestDict](amazon_data_exchange/models/v1_data_sets_revisions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[CreateRevisionResponse](amazon_data_exchange/models/create_revision_response.py), [CreateRevisionErrorBody](amazon_data_exchange/errors/create_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRevisionResponse](amazon_data_exchange/models/create_revision_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRevisionErrorBody](amazon_data_exchange/errors/create_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_revision(data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation deletes a revision.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.delete_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRevisionErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.delete_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [DeleteRevisionErrorBody](amazon_data_exchange/errors/delete_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRevisionErrorBody](amazon_data_exchange/errors/delete_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_revision(data_set_id: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRevisionResponse, GetRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns information about a revision.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.get_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRevisionErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.get_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[GetRevisionResponse](amazon_data_exchange/models/get_revision_response.py), [GetRevisionErrorBody](amazon_data_exchange/errors/get_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRevisionResponse](amazon_data_exchange/models/get_revision_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRevisionErrorBody](amazon_data_exchange/errors/get_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_set_revisions(data_set_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSetRevisionsResponse, ListDataSetRevisionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists a data set's revisions sorted by CreatedAt in descending order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.list_data_set_revisions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetRevisionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetRevisionsErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.list_data_set_revisions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetRevisionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results returned by a single call.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token value retrieved from a previous call to access the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListDataSetRevisionsResponse](amazon_data_exchange/models/list_data_set_revisions_response.py), [ListDataSetRevisionsErrorBody](amazon_data_exchange/errors/list_data_set_revisions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSetRevisionsResponse](amazon_data_exchange/models/list_data_set_revisions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSetRevisionsErrorBody](amazon_data_exchange/errors/list_data_set_revisions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_revision(data_set_id: str, revision_id: str, *, body: V1DataSetsRevisionsRequestUpdateRevision | V1DataSetsRevisionsRequestUpdateRevisionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRevisionResponse, UpdateRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation updates a revision.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.update_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRevisionErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.update_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRevisionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_set_id</code> | <code>str</code> | The unique identifier for a data set. |
| <code>revision_id</code> | <code>str</code> | The unique identifier for a revision. |
| <code>body</code> | <code>[V1DataSetsRevisionsRequestUpdateRevision](amazon_data_exchange/models/v1_data_sets_revisions_request_update_revision.py) \| [V1DataSetsRevisionsRequestUpdateRevisionDict](amazon_data_exchange/models/v1_data_sets_revisions_request_update_revision.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[UpdateRevisionResponse](amazon_data_exchange/models/update_revision_response.py), [UpdateRevisionErrorBody](amazon_data_exchange/errors/update_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRevisionResponse](amazon_data_exchange/models/update_revision_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRevisionErrorBody](amazon_data_exchange/errors/update_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_data_exchange/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_data_exchange/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_data_exchange/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_data_exchange/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_data_exchange/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_data_exchange/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_data_exchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_data_exchange/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists the tags on the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | An Amazon Resource Name (ARN) that uniquely identifies an AWS resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;[ListTagsForResourceResponse](amazon_data_exchange/models/list_tags_for_resource_response.py), [RawError](amazon_data_exchange/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_data_exchange/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_data_exchange/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation tags a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | An Amazon Resource Name (ARN) that uniquely identifies an AWS resource. |
| <code>body</code> | <code>[TagsRequest](amazon_data_exchange/models/tags_request.py) \| [TagsRequestDict](amazon_data_exchange/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [RawError](amazon_data_exchange/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_data_exchange/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation removes one or more tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | An Amazon Resource Name (ARN) that uniquely identifies an AWS resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The key tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_data_exchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_data_exchange/core/results.py)&#91;str, [RawError](amazon_data_exchange/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_data_exchange/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

