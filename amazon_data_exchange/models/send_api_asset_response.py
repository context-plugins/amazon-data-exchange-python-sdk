from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendApiAssetResponse(SdkBaseModel):
    body: Optional[str] = Field(default=UNSET, alias="Body")
    """The response body from the underlying API tracked by the API asset."""

    response_headers: Optional[dict[str, str]] = Field(default=UNSET, alias="ResponseHeaders")
    """The response headers from the underlying API tracked by the API asset."""


class SendApiAssetResponseDict(TypedDict):
    body: NotRequired[str]
    response_headers: NotRequired[dict[str, str]]
