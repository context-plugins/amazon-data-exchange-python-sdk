from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .details import Details, DetailsDict


class JobError(SdkBaseModel):
    code: str = Field(alias="Code")
    """The code for the job error."""

    details: Optional[Details] = Field(default=UNSET, alias="Details")
    limit_name: Optional[str] = Field(default=UNSET, alias="LimitName")
    """The name of the limit that was reached."""

    limit_value: Optional[float] = Field(default=UNSET, alias="LimitValue")
    """The value of the exceeded limit."""

    message: str = Field(alias="Message")
    """The message related to the job error."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The unique identifier for the resource related to the error."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource related to the error."""


class JobErrorDict(TypedDict):
    code: str
    details: NotRequired[DetailsDict]
    limit_name: NotRequired[str]
    limit_value: NotRequired[float]
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
