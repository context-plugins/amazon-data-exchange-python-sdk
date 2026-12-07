from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str] = Field(alias="Tags")
    """A label that consists of a customer-defined key and an optional value."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
