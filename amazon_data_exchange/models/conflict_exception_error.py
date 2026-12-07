from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """The request couldn't be completed because it conflicted with the current state of the resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The unique identifier for the resource with the conflict."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of the resource with the conflict."""


class ConflictExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
