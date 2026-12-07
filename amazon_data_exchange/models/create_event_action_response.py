from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action import Action, ActionDict
from .event import Event, EventDict


class CreateEventActionResponse(SdkBaseModel):
    action: Optional[Action] = Field(default=UNSET, alias="Action")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN for the event action."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the event action was created, in ISO 8601 format."""

    event: Optional[Event] = Field(default=UNSET, alias="Event")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the event action."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags for the event action."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the event action was last updated, in ISO 8601 format."""


class CreateEventActionResponseDict(TypedDict):
    action: NotRequired[ActionDict]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    event: NotRequired[EventDict]
    id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    updated_at: NotRequired[RFC3339DateTime]
