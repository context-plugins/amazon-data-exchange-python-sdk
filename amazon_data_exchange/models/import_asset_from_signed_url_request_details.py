from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportAssetFromSignedUrlRequestDetails(SdkBaseModel):
    asset_name: str = Field(alias="AssetName")
    """The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this import job."""

    md5_hash: str = Field(alias="Md5Hash")
    """The Base64-encoded Md5 hash for the asset, used to ensure the integrity of the file at that location."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this import request."""


class ImportAssetFromSignedUrlRequestDetailsDict(TypedDict):
    asset_name: str
    data_set_id: str
    md5_hash: str
    revision_id: str
