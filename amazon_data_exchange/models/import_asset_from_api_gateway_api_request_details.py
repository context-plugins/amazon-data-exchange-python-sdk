from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportAssetFromApiGatewayApiRequestDetails(SdkBaseModel):
    api_description: Optional[str] = Field(default=UNSET, alias="ApiDescription")
    """The API description. Markdown supported."""

    api_id: str = Field(alias="ApiId")
    """The API Gateway API ID."""

    api_key: Optional[str] = Field(default=UNSET, alias="ApiKey")
    """The API Gateway API key."""

    api_name: str = Field(alias="ApiName")
    """The API name."""

    api_specification_md5_hash: str = Field(alias="ApiSpecificationMd5Hash")
    """The Base64-encoded MD5 hash of the OpenAPI 3.0 JSON API specification file. It is used to ensure the integrity of
    the file."""

    data_set_id: str = Field(alias="DataSetId")
    """The data set ID."""

    protocol_type: str = Field(alias="ProtocolType")
    """The protocol type."""

    revision_id: str = Field(alias="RevisionId")
    """The revision ID."""

    stage: str = Field(alias="Stage")
    """The API stage."""


class ImportAssetFromApiGatewayApiRequestDetailsDict(TypedDict):
    api_description: NotRequired[str]
    api_id: str
    api_key: NotRequired[str]
    api_name: str
    api_specification_md5_hash: str
    data_set_id: str
    protocol_type: str
    revision_id: str
    stage: str
