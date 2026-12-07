from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revision_published import RevisionPublished, RevisionPublishedDict


class Event(SdkBaseModel):
    revision_published: Optional[RevisionPublished] = Field(default=UNSET, alias="RevisionPublished")


class EventDict(TypedDict):
    revision_published: NotRequired[RevisionPublishedDict]
