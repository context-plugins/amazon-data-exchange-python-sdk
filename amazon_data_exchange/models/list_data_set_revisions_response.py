from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revision_entry import RevisionEntry, RevisionEntryDict


class ListDataSetRevisionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token value retrieved from a previous call to access the next page of results."""

    revisions: Optional[list[RevisionEntry]] = Field(default=UNSET, alias="Revisions")
    """The asset objects listed by the request."""


class ListDataSetRevisionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    revisions: NotRequired[list[RevisionEntryDict]]
