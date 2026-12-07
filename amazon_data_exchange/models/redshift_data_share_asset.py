from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftDataShareAsset(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the datashare asset."""


class RedshiftDataShareAssetDict(TypedDict):
    arn: str
