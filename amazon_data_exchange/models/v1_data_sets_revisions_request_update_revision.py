from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1DataSetsRevisionsRequestUpdateRevision(SdkBaseModel):
    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """An optional comment about the revision."""

    finalized: Optional[bool] = Field(default=UNSET, alias="Finalized")
    """Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After
    it's in this read-only state, you can publish the revision to your products."""


class V1DataSetsRevisionsRequestUpdateRevisionDict(TypedDict):
    comment: NotRequired[str]
    finalized: NotRequired[bool]
