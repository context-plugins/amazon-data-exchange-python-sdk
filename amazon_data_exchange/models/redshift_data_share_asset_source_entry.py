from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftDataShareAssetSourceEntry(SdkBaseModel):
    data_share_arn: str = Field(alias="DataShareArn")
    """The Amazon Resource Name (ARN) of the datashare asset."""


class RedshiftDataShareAssetSourceEntryDict(TypedDict):
    data_share_arn: str
