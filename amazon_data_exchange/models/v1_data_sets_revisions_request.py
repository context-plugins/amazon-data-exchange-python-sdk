from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1DataSetsRevisionsRequest(SdkBaseModel):
    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """An optional comment about the revision."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A revision tag is an optional label that you can assign to a revision when you create it. Each tag consists of a
    key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control
    in IAM policies to control access to these data sets and revisions."""


class V1DataSetsRevisionsRequestDict(TypedDict):
    comment: NotRequired[str]
    tags: NotRequired[dict[str, str]]
