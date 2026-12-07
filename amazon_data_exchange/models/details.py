from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_source_entry import AssetSourceEntry, AssetSourceEntryDict
from .import_asset_from_signed_url_job_error_details import (
    ImportAssetFromSignedUrlJobErrorDetails,
    ImportAssetFromSignedUrlJobErrorDetailsDict,
)


class Details(SdkBaseModel):
    import_asset_from_signed_url_job_error_details: Optional[ImportAssetFromSignedUrlJobErrorDetails] = Field(
        default=UNSET, alias="ImportAssetFromSignedUrlJobErrorDetails"
    )
    import_assets_from_s3_job_error_details: Optional[list[AssetSourceEntry]] = Field(
        default=UNSET, alias="ImportAssetsFromS3JobErrorDetails"
    )
    """Details about the job error."""


class DetailsDict(TypedDict):
    import_asset_from_signed_url_job_error_details: NotRequired[ImportAssetFromSignedUrlJobErrorDetailsDict]
    import_assets_from_s3_job_error_details: NotRequired[list[AssetSourceEntryDict]]
