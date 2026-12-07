from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_action_entry import EventActionEntry, EventActionEntryDict


class ListEventActionsResponse(SdkBaseModel):
    event_actions: Optional[list[EventActionEntry]] = Field(default=UNSET, alias="EventActions")
    """The event action objects listed by the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token value retrieved from a previous call to access the next page of results."""


class ListEventActionsResponseDict(TypedDict):
    event_actions: NotRequired[list[EventActionEntryDict]]
    next_token: NotRequired[str]
