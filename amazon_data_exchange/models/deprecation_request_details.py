from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DeprecationRequestDetails(SdkBaseModel):
    deprecation_at: RFC3339DateTime = Field(alias="DeprecationAt")
    """A datetime in the future when the data set will be deprecated."""


class DeprecationRequestDetailsDict(TypedDict):
    deprecation_at: RFC3339DateTime
