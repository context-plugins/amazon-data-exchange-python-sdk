from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_configuration import AssetConfiguration, AssetConfigurationDict
from .job_error import JobError, JobErrorDict
from .response_details import ResponseDetails, ResponseDetailsDict


class CreateJobResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN for the job."""

    asset_configuration: Optional[AssetConfiguration] = Field(default=UNSET, alias="AssetConfiguration")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the job was created, in ISO 8601 format."""

    details: Optional[ResponseDetails] = Field(default=UNSET, alias="Details")
    errors: Optional[list[JobError]] = Field(default=UNSET, alias="Errors")
    """The errors associated with jobs."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the job."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the job."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The job type."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the job was last updated, in ISO 8601 format."""


class CreateJobResponseDict(TypedDict):
    arn: NotRequired[str]
    asset_configuration: NotRequired[AssetConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    details: NotRequired[ResponseDetailsDict]
    errors: NotRequired[list[JobErrorDict]]
    id: NotRequired[str]
    state: NotRequired[str]
    type_: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
