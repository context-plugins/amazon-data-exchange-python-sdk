from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lf_resource_details import LfResourceDetails, LfResourceDetailsDict


class LfTagPolicyDetails(SdkBaseModel):
    catalog_id: str = Field(alias="CatalogId")
    """The identifier for the AWS Glue Data Catalog."""

    resource_type: str = Field(alias="ResourceType")
    """The resource type for which the LF-tag policy applies."""

    resource_details: LfResourceDetails = Field(alias="ResourceDetails")


class LfTagPolicyDetailsDict(TypedDict):
    catalog_id: str
    resource_type: str
    resource_details: LfResourceDetailsDict
