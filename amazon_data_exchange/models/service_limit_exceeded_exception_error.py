from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceLimitExceededExceptionError(SdkBaseModel):
    limit_name: Optional[str] = Field(default=UNSET, alias="LimitName")
    """The name of the limit that was reached."""

    limit_value: Optional[float] = Field(default=UNSET, alias="LimitValue")
    """The value of the exceeded limit."""

    message: str = Field(alias="Message")
    """The request has exceeded the quotas imposed by the service."""


class ServiceLimitExceededExceptionErrorDict(TypedDict):
    limit_name: NotRequired[str]
    limit_value: NotRequired[float]
    message: str
