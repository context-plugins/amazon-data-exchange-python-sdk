from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApiGatewayApiAsset(SdkBaseModel):
    api_description: Optional[str] = Field(default=UNSET, alias="ApiDescription")
    """The API description of the API asset."""

    api_endpoint: Optional[str] = Field(default=UNSET, alias="ApiEndpoint")
    """The API endpoint of the API asset."""

    api_id: Optional[str] = Field(default=UNSET, alias="ApiId")
    """The unique identifier of the API asset."""

    api_key: Optional[str] = Field(default=UNSET, alias="ApiKey")
    """The API key of the API asset."""

    api_name: Optional[str] = Field(default=UNSET, alias="ApiName")
    """The API name of the API asset."""

    api_specification_download_url: Optional[str] = Field(default=UNSET, alias="ApiSpecificationDownloadUrl")
    """The download URL of the API specification of the API asset."""

    api_specification_download_url_expires_at: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ApiSpecificationDownloadUrlExpiresAt"
    )
    """The date and time that the upload URL expires, in ISO 8601 format."""

    protocol_type: Optional[str] = Field(default=UNSET, alias="ProtocolType")
    """The protocol type of the API asset."""

    stage: Optional[str] = Field(default=UNSET, alias="Stage")
    """The stage of the API asset."""


class ApiGatewayApiAssetDict(TypedDict):
    api_description: NotRequired[str]
    api_endpoint: NotRequired[str]
    api_id: NotRequired[str]
    api_key: NotRequired[str]
    api_name: NotRequired[str]
    api_specification_download_url: NotRequired[str]
    api_specification_download_url_expires_at: NotRequired[RFC3339DateTime]
    protocol_type: NotRequired[str]
    stage: NotRequired[str]
