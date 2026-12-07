from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalServerException(SdkBaseModel):
    message: str = Field(alias="Message")
    """The message identifying the service exception that occurred."""


class InternalServerExceptionDict(TypedDict):
    message: str
