from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportAssetFromSignedUrlJobErrorDetails(SdkBaseModel):
    asset_name: str = Field(alias="AssetName")
    """Details about the job error."""


class ImportAssetFromSignedUrlJobErrorDetailsDict(TypedDict):
    asset_name: str
