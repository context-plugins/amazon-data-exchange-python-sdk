from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_export_revision_destination_entry import (
    AutoExportRevisionDestinationEntry,
    AutoExportRevisionDestinationEntryDict,
)
from .export_server_side_encryption import ExportServerSideEncryption, ExportServerSideEncryptionDict


class AutoExportRevisionToS3RequestDetails(SdkBaseModel):
    encryption: Optional[ExportServerSideEncryption] = Field(default=UNSET, alias="Encryption")
    revision_destination: AutoExportRevisionDestinationEntry = Field(alias="RevisionDestination")


class AutoExportRevisionToS3RequestDetailsDict(TypedDict):
    encryption: NotRequired[ExportServerSideEncryptionDict]
    revision_destination: AutoExportRevisionDestinationEntryDict
