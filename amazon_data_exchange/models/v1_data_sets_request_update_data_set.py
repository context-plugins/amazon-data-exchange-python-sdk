from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1DataSetsRequestUpdateDataSet(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the data set."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the data set."""


class V1DataSetsRequestUpdateDataSetDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
