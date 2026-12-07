from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .schema_change_details import SchemaChangeDetails, SchemaChangeDetailsDict


class SchemaChangeRequestDetails(SdkBaseModel):
    changes: Optional[list[SchemaChangeDetails]] = Field(default=UNSET, alias="Changes")
    """List of schema changes happening in the scope of this notification. This can have up to 100 entries."""

    schema_change_at: RFC3339DateTime = Field(alias="SchemaChangeAt")
    """A date in the future when the schema change is taking effect."""


class SchemaChangeRequestDetailsDict(TypedDict):
    changes: NotRequired[list[SchemaChangeDetailsDict]]
    schema_change_at: RFC3339DateTime
