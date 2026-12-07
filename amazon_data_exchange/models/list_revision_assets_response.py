from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_entry import AssetEntry, AssetEntryDict


class ListRevisionAssetsResponse(SdkBaseModel):
    assets: Optional[list[AssetEntry]] = Field(default=UNSET, alias="Assets")
    """The asset objects listed by the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token value retrieved from a previous call to access the next page of results."""


class ListRevisionAssetsResponseDict(TypedDict):
    assets: NotRequired[list[AssetEntryDict]]
    next_token: NotRequired[str]
