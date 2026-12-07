from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_configuration import AssetConfiguration, AssetConfigurationDict
from .job_error import JobError, JobErrorDict
from .response_details import ResponseDetails, ResponseDetailsDict


class JobEntry(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN for the job."""

    asset_configuration: Optional[AssetConfiguration] = Field(default=UNSET, alias="AssetConfiguration")
    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The date and time that the job was created, in ISO 8601 format."""

    details: ResponseDetails = Field(alias="Details")
    errors: Optional[list[JobError]] = Field(default=UNSET, alias="Errors")
    """Errors for jobs."""

    id: str = Field(alias="Id")
    """The unique identifier for the job."""

    state: str = Field(alias="State")
    """The state of the job."""

    type_: str = Field(alias="Type")
    """The job type."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The date and time that the job was last updated, in ISO 8601 format."""


class JobEntryDict(TypedDict):
    arn: str
    asset_configuration: NotRequired[AssetConfigurationDict]
    created_at: RFC3339DateTime
    details: ResponseDetailsDict
    errors: NotRequired[list[JobErrorDict]]
    id: str
    state: str
    type_: str
    updated_at: RFC3339DateTime
