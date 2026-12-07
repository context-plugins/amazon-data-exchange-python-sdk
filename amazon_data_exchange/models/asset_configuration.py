from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AssetConfiguration(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be applied to assets created by the job."""


class AssetConfigurationDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
