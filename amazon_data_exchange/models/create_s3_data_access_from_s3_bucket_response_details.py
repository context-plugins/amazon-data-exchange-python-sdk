from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_data_access_asset_source_entry import S3DataAccessAssetSourceEntry, S3DataAccessAssetSourceEntryDict


class CreateS3DataAccessFromS3BucketResponseDetails(SdkBaseModel):
    asset_source: S3DataAccessAssetSourceEntry = Field(alias="AssetSource")
    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for this data set."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision."""


class CreateS3DataAccessFromS3BucketResponseDetailsDict(TypedDict):
    asset_source: S3DataAccessAssetSourceEntryDict
    data_set_id: str
    revision_id: str
