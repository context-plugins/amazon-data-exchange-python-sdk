from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_destination_entry import AssetDestinationEntry, AssetDestinationEntryDict
from .export_server_side_encryption import ExportServerSideEncryption, ExportServerSideEncryptionDict


class ExportAssetsToS3ResponseDetails(SdkBaseModel):
    asset_destinations: list[AssetDestinationEntry] = Field(alias="AssetDestinations")
    """The destination in Amazon S3 where the asset is exported."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this export job."""

    encryption: Optional[ExportServerSideEncryption] = Field(default=UNSET, alias="Encryption")
    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this export response."""


class ExportAssetsToS3ResponseDetailsDict(TypedDict):
    asset_destinations: list[AssetDestinationEntryDict]
    data_set_id: str
    encryption: NotRequired[ExportServerSideEncryptionDict]
    revision_id: str
