from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_entry import JobEntry, JobEntryDict


class ListJobsResponse(SdkBaseModel):
    jobs: Optional[list[JobEntry]] = Field(default=UNSET, alias="Jobs")
    """The jobs listed by the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token value retrieved from a previous call to access the next page of results."""


class ListJobsResponseDict(TypedDict):
    jobs: NotRequired[list[JobEntryDict]]
    next_token: NotRequired[str]
