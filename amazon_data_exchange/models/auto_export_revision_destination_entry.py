from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoExportRevisionDestinationEntry(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket that is the destination for the event action."""

    key_pattern: Optional[str] = Field(default=UNSET, alias="KeyPattern")
    """A string representing the pattern for generated names of the individual assets in the revision. For more
    information about key patterns, see Key patterns when exporting revisions."""


class AutoExportRevisionDestinationEntryDict(TypedDict):
    bucket: str
    key_pattern: NotRequired[str]
