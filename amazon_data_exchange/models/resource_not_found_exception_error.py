from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """The resource couldn't be found."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The unique identifier for the resource that couldn't be found."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource that couldn't be found."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
