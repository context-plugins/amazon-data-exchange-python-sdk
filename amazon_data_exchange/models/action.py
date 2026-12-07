from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_export_revision_to_s3_request_details import (
    AutoExportRevisionToS3RequestDetails,
    AutoExportRevisionToS3RequestDetailsDict,
)


class Action(SdkBaseModel):
    export_revision_to_s3: Optional[AutoExportRevisionToS3RequestDetails] = Field(
        default=UNSET, alias="ExportRevisionToS3"
    )


class ActionDict(TypedDict):
    export_revision_to_s3: NotRequired[AutoExportRevisionToS3RequestDetailsDict]
