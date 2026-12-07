from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .action import Action, ActionDict
from .event import Event, EventDict


class EventActionEntry(SdkBaseModel):
    action: Action = Field(alias="Action")
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) for the event action."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The date and time that the event action was created, in ISO 8601 format."""

    event: Event = Field(alias="Event")
    id: str = Field(alias="Id")
    """The unique identifier for the event action."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The date and time that the event action was last updated, in ISO 8601 format."""


class EventActionEntryDict(TypedDict):
    action: ActionDict
    arn: str
    created_at: RFC3339DateTime
    event: EventDict
    id: str
    updated_at: RFC3339DateTime
