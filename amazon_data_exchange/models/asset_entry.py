from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_details import AssetDetails, AssetDetailsDict


class AssetEntry(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN for the asset."""

    asset_details: AssetDetails = Field(alias="AssetDetails")
    asset_type: str = Field(alias="AssetType")
    """The type of asset that is added to a data set."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The date and time that the asset was created, in ISO 8601 format."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this asset."""

    id: str = Field(alias="Id")
    """The unique identifier for the asset."""

    name: str = Field(alias="Name")
    """The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When
    exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon
    API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is
    used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in LF-tag
    policy" or "Table(s) included in LF-tag policy" are used as the asset name."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this asset."""

    source_id: Optional[str] = Field(default=UNSET, alias="SourceId")
    """The asset ID of the owned asset corresponding to the entitled asset being viewed. This parameter is returned when
    an asset owner is viewing the entitled copy of its owned asset."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The date and time that the asset was last updated, in ISO 8601 format."""


class AssetEntryDict(TypedDict):
    arn: str
    asset_details: AssetDetailsDict
    asset_type: str
    created_at: RFC3339DateTime
    data_set_id: str
    id: str
    name: str
    revision_id: str
    source_id: NotRequired[str]
    updated_at: RFC3339DateTime
