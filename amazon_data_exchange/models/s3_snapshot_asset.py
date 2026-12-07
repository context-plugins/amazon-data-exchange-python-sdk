from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3SnapshotAsset(SdkBaseModel):
    size: float = Field(alias="Size")
    """The size of the Amazon S3 object that is the object."""


class S3SnapshotAssetDict(TypedDict):
    size: float
