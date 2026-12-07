from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_server_side_encryption import ExportServerSideEncryption, ExportServerSideEncryptionDict
from .revision_destination_entry import RevisionDestinationEntry, RevisionDestinationEntryDict


class ExportRevisionsToS3ResponseDetails(SdkBaseModel):
    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this export job."""

    encryption: Optional[ExportServerSideEncryption] = Field(default=UNSET, alias="Encryption")
    revision_destinations: list[RevisionDestinationEntry] = Field(alias="RevisionDestinations")
    """The destination in Amazon S3 where the revision is exported."""

    event_action_arn: Optional[str] = Field(default=UNSET, alias="EventActionArn")
    """The Amazon Resource Name (ARN) of the event action."""


class ExportRevisionsToS3ResponseDetailsDict(TypedDict):
    data_set_id: str
    encryption: NotRequired[ExportServerSideEncryptionDict]
    revision_destinations: list[RevisionDestinationEntryDict]
    event_action_arn: NotRequired[str]
