from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .origin_details import OriginDetails, OriginDetailsDict


class CreateDataSetResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN for the data set."""

    asset_type: Optional[str] = Field(default=UNSET, alias="AssetType")
    """The type of asset that is added to a data set."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the data set was created, in ISO 8601 format."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the data set."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the data set."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the data set."""

    origin: Optional[str] = Field(default=UNSET, alias="Origin")
    """A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for
    subscribers)."""

    origin_details: Optional[OriginDetails] = Field(default=UNSET, alias="OriginDetails")
    source_id: Optional[str] = Field(default=UNSET, alias="SourceId")
    """The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is
    returned when a data set owner is viewing the entitled copy of its owned data set."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags for the data set."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the data set was last updated, in ISO 8601 format."""


class CreateDataSetResponseDict(TypedDict):
    arn: NotRequired[str]
    asset_type: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    origin: NotRequired[str]
    origin_details: NotRequired[OriginDetailsDict]
    source_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    updated_at: NotRequired[RFC3339DateTime]
