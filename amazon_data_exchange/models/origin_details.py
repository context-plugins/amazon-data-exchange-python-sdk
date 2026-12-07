from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OriginDetails(SdkBaseModel):
    product_id: Optional[str] = Field(default=UNSET, alias="ProductId")
    """The product ID of the origin of the data set."""

    data_grant_id: Optional[str] = Field(default=UNSET, alias="DataGrantId")
    """The ID of the data grant."""


class OriginDetailsDict(TypedDict):
    product_id: NotRequired[str]
    data_grant_id: NotRequired[str]
