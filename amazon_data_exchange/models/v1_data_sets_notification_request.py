from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_details import NotificationDetails, NotificationDetailsDict
from .scope_details import ScopeDetails, ScopeDetailsDict


class V1DataSetsNotificationRequest(SdkBaseModel):
    scope: Optional[ScopeDetails] = Field(default=UNSET, alias="Scope")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Idempotency key for the notification, this key allows us to deduplicate notifications that are sent in quick
    succession erroneously."""

    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """Free-form text field for providers to add information about their notifications."""

    details: Optional[NotificationDetails] = Field(default=UNSET, alias="Details")
    type_: str = Field(alias="Type")
    """The type of the notification. Describing the kind of event the notification is alerting you to."""


class V1DataSetsNotificationRequestDict(TypedDict):
    scope: NotRequired[ScopeDetailsDict]
    client_token: NotRequired[str]
    comment: NotRequired[str]
    details: NotRequired[NotificationDetailsDict]
    type_: str
