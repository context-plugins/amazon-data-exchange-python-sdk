from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_server_side_encryption import ExportServerSideEncryption, ExportServerSideEncryptionDict
from .revision_destination_entry import RevisionDestinationEntry, RevisionDestinationEntryDict


class ExportRevisionsToS3RequestDetails(SdkBaseModel):
    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this export job."""

    encryption: Optional[ExportServerSideEncryption] = Field(default=UNSET, alias="Encryption")
    revision_destinations: list[RevisionDestinationEntry] = Field(alias="RevisionDestinations")
    """The destination for the revision."""


class ExportRevisionsToS3RequestDetailsDict(TypedDict):
    data_set_id: str
    encryption: NotRequired[ExportServerSideEncryptionDict]
    revision_destinations: list[RevisionDestinationEntryDict]
