from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .asset_source_entry import AssetSourceEntry, AssetSourceEntryDict


class ImportAssetsFromS3ResponseDetails(SdkBaseModel):
    asset_sources: list[AssetSourceEntry] = Field(alias="AssetSources")
    """Is a list of Amazon S3 bucket and object key pairs."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this import job."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this import response."""


class ImportAssetsFromS3ResponseDetailsDict(TypedDict):
    asset_sources: list[AssetSourceEntryDict]
    data_set_id: str
    revision_id: str
