from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .received_data_grant_summaries_entry import ReceivedDataGrantSummariesEntry, ReceivedDataGrantSummariesEntryDict


class ListReceivedDataGrantsResponse(SdkBaseModel):
    data_grant_summaries: Optional[list[ReceivedDataGrantSummariesEntry]] = Field(
        default=UNSET, alias="DataGrantSummaries"
    )
    """An object that contains a list of received data grant information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token used to retrieve the next page of results for this operation."""


class ListReceivedDataGrantsResponseDict(TypedDict):
    data_grant_summaries: NotRequired[list[ReceivedDataGrantSummariesEntryDict]]
    next_token: NotRequired[str]
