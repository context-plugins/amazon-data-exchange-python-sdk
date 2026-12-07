from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class V1DataGrantsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the data grant."""

    grant_distribution_scope: str = Field(alias="GrantDistributionScope")
    """The distribution scope of the data grant."""

    receiver_principal: str = Field(alias="ReceiverPrincipal")
    """The Amazon Web Services account ID of the data grant receiver."""

    source_data_set_id: str = Field(alias="SourceDataSetId")
    """The ID of the data set used to create the data grant."""

    ends_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndsAt")
    """The timestamp of when access to the associated data set ends."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the data grant."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to add to the data grant. A tag is a key-value pair."""


class V1DataGrantsRequestDict(TypedDict):
    name: str
    grant_distribution_scope: str
    receiver_principal: str
    source_data_set_id: str
    ends_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
