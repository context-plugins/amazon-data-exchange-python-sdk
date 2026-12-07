from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .redshift_data_share_asset_source_entry import (
    RedshiftDataShareAssetSourceEntry,
    RedshiftDataShareAssetSourceEntryDict,
)


class ImportAssetsFromRedshiftDataSharesResponseDetails(SdkBaseModel):
    asset_sources: list[RedshiftDataShareAssetSourceEntry] = Field(alias="AssetSources")
    """A list of Amazon Redshift datashare asset sources."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this import job."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this import job."""


class ImportAssetsFromRedshiftDataSharesResponseDetailsDict(TypedDict):
    asset_sources: list[RedshiftDataShareAssetSourceEntryDict]
    data_set_id: str
    revision_id: str
