from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict


class V1EventActionsRequestUpdateEventAction(SdkBaseModel):
    action: Optional[Action] = Field(default=UNSET, alias="Action")


class V1EventActionsRequestUpdateEventActionDict(TypedDict):
    action: NotRequired[ActionDict]
