from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetDestinationEntry(SdkBaseModel):
    asset_id: str = Field(alias="AssetId")
    """The unique identifier for the asset."""

    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket that is the destination for the asset."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The name of the object in Amazon S3 for the asset."""


class AssetDestinationEntryDict(TypedDict):
    asset_id: str
    bucket: str
    key: NotRequired[str]
