from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RevisionDestinationEntry(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket that is the destination for the assets in the revision."""

    key_pattern: Optional[str] = Field(default=UNSET, alias="KeyPattern")
    """A string representing the pattern for generated names of the individual assets in the revision. For more
    information about key patterns, see Key patterns when exporting revisions."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision."""


class RevisionDestinationEntryDict(TypedDict):
    bucket: str
    key_pattern: NotRequired[str]
    revision_id: str
