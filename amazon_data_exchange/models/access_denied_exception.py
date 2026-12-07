from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessDeniedException(SdkBaseModel):
    message: str = Field(alias="Message")
    """Access to the resource is denied."""


class AccessDeniedExceptionDict(TypedDict):
    message: str
