from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchemaChangeDetails(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of the changing field. This value can be up to 255 characters long."""

    type_: str = Field(alias="Type")
    """Is the field being added, removed, or modified?"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of what's changing about this field. This value can be up to 512 characters long."""


class SchemaChangeDetailsDict(TypedDict):
    name: str
    type_: str
    description: NotRequired[str]
