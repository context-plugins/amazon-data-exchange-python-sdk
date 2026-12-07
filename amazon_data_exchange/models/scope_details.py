from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lake_formation_tag_policy_details import LakeFormationTagPolicyDetails, LakeFormationTagPolicyDetailsDict
from .redshift_data_share_details import RedshiftDataShareDetails, RedshiftDataShareDetailsDict
from .s3_data_access_details import S3DataAccessDetails, S3DataAccessDetailsDict


class ScopeDetails(SdkBaseModel):
    lake_formation_tag_policies: Optional[list[LakeFormationTagPolicyDetails]] = Field(
        default=UNSET, alias="LakeFormationTagPolicies"
    )
    """Underlying LF resources that will be affected by this notification."""

    redshift_data_shares: Optional[list[RedshiftDataShareDetails]] = Field(default=UNSET, alias="RedshiftDataShares")
    """Underlying Redshift resources that will be affected by this notification."""

    s3_data_accesses: Optional[list[S3DataAccessDetails]] = Field(default=UNSET, alias="S3DataAccesses")
    """Underlying S3 resources that will be affected by this notification."""


class ScopeDetailsDict(TypedDict):
    lake_formation_tag_policies: NotRequired[list[LakeFormationTagPolicyDetailsDict]]
    redshift_data_shares: NotRequired[list[RedshiftDataShareDetailsDict]]
    s3_data_accesses: NotRequired[list[S3DataAccessDetailsDict]]
