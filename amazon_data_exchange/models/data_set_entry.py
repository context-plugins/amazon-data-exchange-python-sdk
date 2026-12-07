from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .origin_details import OriginDetails, OriginDetailsDict


class DataSetEntry(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN for the data set."""

    asset_type: str = Field(alias="AssetType")
    """The type of asset that is added to a data set."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The date and time that the data set was created, in ISO 8601 format."""

    description: str = Field(alias="Description")
    """The description for the data set."""

    id: str = Field(alias="Id")
    """The unique identifier for the data set."""

    name: str = Field(alias="Name")
    """The name of the data set."""

    origin: str = Field(alias="Origin")
    """A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for
    subscribers)."""

    origin_details: Optional[OriginDetails] = Field(default=UNSET, alias="OriginDetails")
    source_id: Optional[str] = Field(default=UNSET, alias="SourceId")
    """The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is
    returned when a data set owner is viewing the entitled copy of its owned data set."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The date and time that the data set was last updated, in ISO 8601 format."""


class DataSetEntryDict(TypedDict):
    arn: str
    asset_type: str
    created_at: RFC3339DateTime
    description: str
    id: str
    name: str
    origin: str
    origin_details: NotRequired[OriginDetailsDict]
    source_id: NotRequired[str]
    updated_at: RFC3339DateTime
