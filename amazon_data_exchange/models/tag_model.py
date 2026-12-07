from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key of the tag."""

    value: str = Field(alias="Value")
    """The value of the tag."""


class TagModelDict(TypedDict):
    key: str
    value: str
