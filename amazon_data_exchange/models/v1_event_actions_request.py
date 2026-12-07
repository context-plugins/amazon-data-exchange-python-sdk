from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .event import Event, EventDict


class V1EventActionsRequest(SdkBaseModel):
    action: Action = Field(alias="Action")
    event: Event = Field(alias="Event")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Key-value pairs that you can associate with the event action."""


class V1EventActionsRequestDict(TypedDict):
    action: ActionDict
    event: EventDict
    tags: NotRequired[dict[str, str]]
