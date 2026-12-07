from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3DataAccessDetails(SdkBaseModel):
    key_prefixes: Optional[list[str]] = Field(default=UNSET, alias="KeyPrefixes")
    """A list of the key prefixes affected by this notification. This can have up to 50 entries."""

    keys: Optional[list[str]] = Field(default=UNSET, alias="Keys")
    """A list of the keys affected by this notification. This can have up to 50 entries."""


class S3DataAccessDetailsDict(TypedDict):
    key_prefixes: NotRequired[list[str]]
    keys: NotRequired[list[str]]
