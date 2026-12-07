from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImportAssetFromApiGatewayApiResponseDetails(SdkBaseModel):
    api_description: Optional[str] = Field(default=UNSET, alias="ApiDescription")
    """The API description."""

    api_id: str = Field(alias="ApiId")
    """The API ID."""

    api_key: Optional[str] = Field(default=UNSET, alias="ApiKey")
    """The API key."""

    api_name: str = Field(alias="ApiName")
    """The API name."""

    api_specification_md5_hash: str = Field(alias="ApiSpecificationMd5Hash")
    """The Base64-encoded Md5 hash for the API asset, used to ensure the integrity of the API at that location."""

    api_specification_upload_url: str = Field(alias="ApiSpecificationUploadUrl")
    """The upload URL of the API specification."""

    api_specification_upload_url_expires_at: RFC3339DateTime = Field(alias="ApiSpecificationUploadUrlExpiresAt")
    """The date and time that the upload URL expires, in ISO 8601 format."""

    data_set_id: str = Field(alias="DataSetId")
    """The data set ID."""

    protocol_type: str = Field(alias="ProtocolType")
    """The protocol type."""

    revision_id: str = Field(alias="RevisionId")
    """The revision ID."""

    stage: str = Field(alias="Stage")
    """The API stage."""


class ImportAssetFromApiGatewayApiResponseDetailsDict(TypedDict):
    api_description: NotRequired[str]
    api_id: str
    api_key: NotRequired[str]
    api_name: str
    api_specification_md5_hash: str
    api_specification_upload_url: str
    api_specification_upload_url_expires_at: RFC3339DateTime
    data_set_id: str
    protocol_type: str
    revision_id: str
    stage: str
