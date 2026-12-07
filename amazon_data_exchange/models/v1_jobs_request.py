from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_configuration import AssetConfiguration, AssetConfigurationDict
from .request_details import RequestDetails, RequestDetailsDict


class V1JobsRequest(SdkBaseModel):
    asset_configuration: Optional[AssetConfiguration] = Field(default=UNSET, alias="AssetConfiguration")
    details: RequestDetails = Field(alias="Details")
    type_: str = Field(alias="Type")
    """The type of job to be created."""


class V1JobsRequestDict(TypedDict):
    asset_configuration: NotRequired[AssetConfigurationDict]
    details: RequestDetailsDict
    type_: str
