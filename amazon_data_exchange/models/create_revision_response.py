from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateRevisionResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN for the revision."""

    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """An optional comment about the revision."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the revision was created, in ISO 8601 format."""

    data_set_id: Optional[str] = Field(default=UNSET, alias="DataSetId")
    """The unique identifier for the data set associated with the data set revision."""

    finalized: Optional[bool] = Field(default=UNSET, alias="Finalized")
    """To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision
    tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only
    state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data
    Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action.
    When using the API, revisions are uniquely identified by their ARN."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the revision."""

    source_id: Optional[str] = Field(default=UNSET, alias="SourceId")
    """The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is
    returned when a revision owner is viewing the entitled copy of its owned revision."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags for the revision."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the revision was last updated, in ISO 8601 format."""

    revocation_comment: Optional[str] = Field(default=UNSET, alias="RevocationComment")
    """A required comment to inform subscribers of the reason their access to the revision was revoked."""

    revoked: Optional[bool] = Field(default=UNSET, alias="Revoked")
    """A status indicating that subscribers' access to the revision was revoked."""

    revoked_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RevokedAt")
    """The date and time that the revision was revoked, in ISO 8601 format."""


class CreateRevisionResponseDict(TypedDict):
    arn: NotRequired[str]
    comment: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    data_set_id: NotRequired[str]
    finalized: NotRequired[bool]
    id: NotRequired[str]
    source_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    updated_at: NotRequired[RFC3339DateTime]
    revocation_comment: NotRequired[str]
    revoked: NotRequired[bool]
    revoked_at: NotRequired[RFC3339DateTime]
