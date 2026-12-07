from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_update_request_details import DataUpdateRequestDetails, DataUpdateRequestDetailsDict
from .deprecation_request_details import DeprecationRequestDetails, DeprecationRequestDetailsDict
from .schema_change_request_details import SchemaChangeRequestDetails, SchemaChangeRequestDetailsDict


class NotificationDetails(SdkBaseModel):
    data_update: Optional[DataUpdateRequestDetails] = Field(default=UNSET, alias="DataUpdate")
    deprecation: Optional[DeprecationRequestDetails] = Field(default=UNSET, alias="Deprecation")
    schema_change: Optional[SchemaChangeRequestDetails] = Field(default=UNSET, alias="SchemaChange")


class NotificationDetailsDict(TypedDict):
    data_update: NotRequired[DataUpdateRequestDetailsDict]
    deprecation: NotRequired[DeprecationRequestDetailsDict]
    schema_change: NotRequired[SchemaChangeRequestDetailsDict]
