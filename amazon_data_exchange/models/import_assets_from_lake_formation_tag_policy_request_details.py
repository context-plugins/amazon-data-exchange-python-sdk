from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_lf_tag_policy_and_permissions import (
    DatabaseLfTagPolicyAndPermissions,
    DatabaseLfTagPolicyAndPermissionsDict,
)
from .table_lf_tag_policy_and_permissions import TableLfTagPolicyAndPermissions, TableLfTagPolicyAndPermissionsDict


class ImportAssetsFromLakeFormationTagPolicyRequestDetails(SdkBaseModel):
    catalog_id: str = Field(alias="CatalogId")
    """The identifier for the AWS Glue Data Catalog."""

    database: Optional[DatabaseLfTagPolicyAndPermissions] = Field(default=UNSET, alias="Database")
    table: Optional[TableLfTagPolicyAndPermissions] = Field(default=UNSET, alias="Table")
    role_arn: str = Field(alias="RoleArn")
    """The IAM role's ARN that allows AWS Data Exchange to assume the role and grant and revoke permissions of
    subscribers to AWS Lake Formation data permissions."""

    data_set_id: str = Field(alias="DataSetId")
    """The unique identifier for the data set associated with this import job."""

    revision_id: str = Field(alias="RevisionId")
    """The unique identifier for the revision associated with this import job."""


class ImportAssetsFromLakeFormationTagPolicyRequestDetailsDict(TypedDict):
    catalog_id: str
    database: NotRequired[DatabaseLfTagPolicyAndPermissionsDict]
    table: NotRequired[TableLfTagPolicyAndPermissionsDict]
    role_arn: str
    data_set_id: str
    revision_id: str
