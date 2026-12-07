from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataGrantSummaryEntry(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the data grant."""

    sender_principal: str = Field(alias="SenderPrincipal")
    """The Amazon Web Services account ID of the data grant sender."""

    receiver_principal: str = Field(alias="ReceiverPrincipal")
    """The Amazon Web Services account ID of the data grant receiver."""

    acceptance_state: str = Field(alias="AcceptanceState")
    """The acceptance state of the data grant."""

    accepted_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AcceptedAt")
    """The timestamp of when the data grant was accepted."""

    ends_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndsAt")
    """The timestamp of when access to the associated data set ends."""

    data_set_id: str = Field(alias="DataSetId")
    """The ID of the data set associated to the data grant."""

    source_data_set_id: str = Field(alias="SourceDataSetId")
    """The ID of the data set used to create the data grant."""

    id: str = Field(alias="Id")
    """The ID of the data grant."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the data grant."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the data grant was created."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The timestamp of when the data grant was last updated."""


class DataGrantSummaryEntryDict(TypedDict):
    name: str
    sender_principal: str
    receiver_principal: str
    acceptance_state: str
    accepted_at: NotRequired[RFC3339DateTime]
    ends_at: NotRequired[RFC3339DateTime]
    data_set_id: str
    source_data_set_id: str
    id: str
    arn: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
