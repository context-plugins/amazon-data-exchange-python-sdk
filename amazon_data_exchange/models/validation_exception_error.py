from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """The message that informs you about what was invalid about the request."""

    exception_cause: Optional[str] = Field(default=UNSET, alias="ExceptionCause")
    """The unique identifier for the resource that couldn't be found."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    exception_cause: NotRequired[str]
