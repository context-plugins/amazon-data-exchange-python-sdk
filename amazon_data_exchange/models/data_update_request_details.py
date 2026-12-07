from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataUpdateRequestDetails(SdkBaseModel):
    data_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DataUpdatedAt")
    """A datetime in the past when the data was updated. This typically means that the underlying resource supporting
    the data set was updated."""


class DataUpdateRequestDetailsDict(TypedDict):
    data_updated_at: NotRequired[RFC3339DateTime]
