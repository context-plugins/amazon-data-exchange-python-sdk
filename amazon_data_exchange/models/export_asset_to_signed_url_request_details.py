from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportAssetToSignedUrlRequestDetails(SdkBaseModel):
    asset_id: str = Field(alias="AssetId")
    """The unique identifier for the asset that is exported to a signed URL."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this export job."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this export request."""


class ExportAssetToSignedUrlRequestDetailsDict(TypedDict):
    asset_id: str
    data_set_id: str
    revision_id: str
