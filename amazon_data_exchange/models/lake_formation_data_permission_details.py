from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lf_tag_policy_details import LfTagPolicyDetails, LfTagPolicyDetailsDict


class LakeFormationDataPermissionDetails(SdkBaseModel):
    lf_tag_policy: Optional[LfTagPolicyDetails] = Field(default=UNSET, alias="LFTagPolicy")


class LakeFormationDataPermissionDetailsDict(TypedDict):
    lf_tag_policy: NotRequired[LfTagPolicyDetailsDict]
