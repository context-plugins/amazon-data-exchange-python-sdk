from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ExportAssetToSignedUrlResponseDetails(SdkBaseModel):
    asset_id: str = Field(alias="AssetId")
    """The unique identifier for the asset associated with this export job."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this export job."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this export response."""

    signed_url: Optional[str] = Field(default=UNSET, alias="SignedUrl")
    """The signed URL for the export request."""

    signed_url_expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SignedUrlExpiresAt")
    """The date and time that the signed URL expires, in ISO 8601 format."""


class ExportAssetToSignedUrlResponseDetailsDict(TypedDict):
    asset_id: str
    data_set_id: str
    revision_id: str
    signed_url: NotRequired[str]
    signed_url_expires_at: NotRequired[RFC3339DateTime]
