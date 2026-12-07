from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LfTag(SdkBaseModel):
    tag_key: str = Field(alias="TagKey")
    """The key name for the LF-tag."""

    tag_values: list[str] = Field(alias="TagValues")
    """A list of LF-tag values."""


class LfTagDict(TypedDict):
    tag_key: str
    tag_values: list[str]
