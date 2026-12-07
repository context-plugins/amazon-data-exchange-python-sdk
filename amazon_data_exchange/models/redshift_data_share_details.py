from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftDataShareDetails(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of the underlying Redshift data share that is being affected by this notification."""

    database: str = Field(alias="Database")
    """The database name in the Redshift data share that is being affected by this notification."""

    function: Optional[str] = Field(default=UNSET, alias="Function")
    """A function name in the Redshift database that is being affected by this notification."""

    table: Optional[str] = Field(default=UNSET, alias="Table")
    """A table name in the Redshift database that is being affected by this notification."""

    schema_value: Optional[str] = Field(default=UNSET, alias="Schema")
    """A schema name in the Redshift database that is being affected by this notification."""

    view: Optional[str] = Field(default=UNSET, alias="View")
    """A view name in the Redshift database that is being affected by this notification."""


class RedshiftDataShareDetailsDict(TypedDict):
    arn: str
    database: str
    function: NotRequired[str]
    table: NotRequired[str]
    schema_value: NotRequired[str]
    view: NotRequired[str]
