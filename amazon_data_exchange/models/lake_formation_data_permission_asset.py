from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lake_formation_data_permission_details import (
    LakeFormationDataPermissionDetails,
    LakeFormationDataPermissionDetailsDict,
)


class LakeFormationDataPermissionAsset(SdkBaseModel):
    lake_formation_data_permission_details: LakeFormationDataPermissionDetails = Field(
        alias="LakeFormationDataPermissionDetails"
    )
    lake_formation_data_permission_type: str = Field(alias="LakeFormationDataPermissionType")
    """The data permission type."""

    permissions: list[str] = Field(alias="Permissions")
    """The permissions granted to the subscribers on the resource."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The IAM role's ARN that allows AWS Data Exchange to assume the role and grant and revoke permissions to AWS Lake
    Formation data permissions."""


class LakeFormationDataPermissionAssetDict(TypedDict):
    lake_formation_data_permission_details: LakeFormationDataPermissionDetailsDict
    lake_formation_data_permission_type: str
    permissions: list[str]
    role_arn: NotRequired[str]
