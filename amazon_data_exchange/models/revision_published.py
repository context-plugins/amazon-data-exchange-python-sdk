from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RevisionPublished(SdkBaseModel):
    data_set_id: str = Field(alias="DataSetId")
    """The data set ID of the published revision."""


class RevisionPublishedDict(TypedDict):
    data_set_id: str
