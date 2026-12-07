from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssetSourceEntry(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket that's part of the source of the asset."""

    key: str = Field(alias="Key")
    """The name of the object in Amazon S3 for the asset."""


class AssetSourceEntryDict(TypedDict):
    bucket: str
    key: str
