from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_details import AssetDetails, AssetDetailsDict


class GetAssetResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN for the asset."""

    asset_details: Optional[AssetDetails] = Field(default=UNSET, alias="AssetDetails")
    asset_type: Optional[str] = Field(default=UNSET, alias="AssetType")
    """The type of asset that is added to a data set."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the asset was created, in ISO 8601 format."""

    data_set_id: Optional[str] = Field(default=UNSET, alias="DataSetId")
    """The unique identifier for the data set associated with this asset."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the asset."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When
    exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon
    API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is
    used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in the
    LF-tag policy" or "Table(s) included in the LF-tag policy" are used as the asset name."""

    revision_id: Optional[str] = Field(default=UNSET, alias="RevisionId")
    """The unique identifier for the revision associated with this asset."""

    source_id: Optional[str] = Field(default=UNSET, alias="SourceId")
    """The asset ID of the owned asset corresponding to the entitled asset being viewed. This parameter is returned when
    an asset owner is viewing the entitled copy of its owned asset."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags for the asset."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the asset was last updated, in ISO 8601 format."""


class GetAssetResponseDict(TypedDict):
    arn: NotRequired[str]
    asset_details: NotRequired[AssetDetailsDict]
    asset_type: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    data_set_id: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    revision_id: NotRequired[str]
    source_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    updated_at: NotRequired[RFC3339DateTime]
