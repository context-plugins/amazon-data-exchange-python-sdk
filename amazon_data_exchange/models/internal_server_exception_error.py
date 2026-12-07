from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalServerExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """The message identifying the service exception that occurred."""


class InternalServerExceptionErrorDict(TypedDict):
    message: str
