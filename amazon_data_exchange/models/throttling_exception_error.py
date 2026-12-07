from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """The limit on the number of requests per second was exceeded."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
