from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_entry import DataSetEntry, DataSetEntryDict


class ListDataSetsResponse(SdkBaseModel):
    data_sets: Optional[list[DataSetEntry]] = Field(default=UNSET, alias="DataSets")
    """The data set objects listed by the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token value retrieved from a previous call to access the next page of results."""


class ListDataSetsResponseDict(TypedDict):
    data_sets: NotRequired[list[DataSetEntryDict]]
    next_token: NotRequired[str]
