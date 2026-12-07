from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_grant_summary_entry import DataGrantSummaryEntry, DataGrantSummaryEntryDict


class ListDataGrantsResponse(SdkBaseModel):
    data_grant_summaries: Optional[list[DataGrantSummaryEntry]] = Field(default=UNSET, alias="DataGrantSummaries")
    """An object that contains a list of data grant information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token used to retrieve the next page of results for this operation."""


class ListDataGrantsResponseDict(TypedDict):
    data_grant_summaries: NotRequired[list[DataGrantSummaryEntryDict]]
    next_token: NotRequired[str]
