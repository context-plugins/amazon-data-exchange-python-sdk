from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LakeFormationTagPolicyDetails(SdkBaseModel):
    database: Optional[str] = Field(default=UNSET, alias="Database")
    """The underlying Glue database that the notification is referring to."""

    table: Optional[str] = Field(default=UNSET, alias="Table")
    """The underlying Glue table that the notification is referring to."""


class LakeFormationTagPolicyDetailsDict(TypedDict):
    database: NotRequired[str]
    table: NotRequired[str]
