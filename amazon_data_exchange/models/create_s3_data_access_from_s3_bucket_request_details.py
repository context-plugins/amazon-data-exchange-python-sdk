from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_data_access_asset_source_entry import S3DataAccessAssetSourceEntry, S3DataAccessAssetSourceEntryDict


class CreateS3DataAccessFromS3BucketRequestDetails(SdkBaseModel):
    asset_source: S3DataAccessAssetSourceEntry = Field(alias="AssetSource")
    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with the creation of this Amazon S3 data access."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for a revision."""


class CreateS3DataAccessFromS3BucketRequestDetailsDict(TypedDict):
    asset_source: S3DataAccessAssetSourceEntryDict
    data_set_id: str
    revision_id: str
