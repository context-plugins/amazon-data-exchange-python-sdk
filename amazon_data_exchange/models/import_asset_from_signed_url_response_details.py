from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImportAssetFromSignedUrlResponseDetails(SdkBaseModel):
    asset_name: str = Field(alias="AssetName")
    """The name for the asset associated with this import job."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this import job."""

    md5_hash: Optional[str] = Field(default=UNSET, alias="Md5Hash")
    """The Base64-encoded Md5 hash for the asset, used to ensure the integrity of the file at that location."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this import response."""

    signed_url: Optional[str] = Field(default=UNSET, alias="SignedUrl")
    """The signed URL."""

    signed_url_expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SignedUrlExpiresAt")
    """The time and date at which the signed URL expires, in ISO 8601 format."""


class ImportAssetFromSignedUrlResponseDetailsDict(TypedDict):
    asset_name: str
    data_set_id: str
    md5_hash: NotRequired[str]
    revision_id: str
    signed_url: NotRequired[str]
    signed_url_expires_at: NotRequired[RFC3339DateTime]
