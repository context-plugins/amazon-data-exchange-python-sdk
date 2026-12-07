from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_key_to_grant import KmsKeyToGrant, KmsKeyToGrantDict


class S3DataAccessAsset(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket hosting data to be shared in the S3 data access."""

    key_prefixes: Optional[list[str]] = Field(default=UNSET, alias="KeyPrefixes")
    """The Amazon S3 bucket used for hosting shared data in the Amazon S3 data access."""

    keys: Optional[list[str]] = Field(default=UNSET, alias="Keys")
    """S3 keys made available using this asset."""

    s3_access_point_alias: Optional[str] = Field(default=UNSET, alias="S3AccessPointAlias")
    """The automatically-generated bucket-style alias for your Amazon S3 Access Point. Customers can access their
    entitled data using the S3 Access Point alias."""

    s3_access_point_arn: Optional[str] = Field(default=UNSET, alias="S3AccessPointArn")
    """The ARN for your Amazon S3 Access Point. Customers can also access their entitled data using the S3 Access Point
    ARN."""

    kms_keys_to_grant: Optional[list[KmsKeyToGrant]] = Field(default=UNSET, alias="KmsKeysToGrant")
    """List of AWS KMS CMKs (Key Management System Customer Managed Keys) and ARNs used to encrypt S3 objects being
    shared in this S3 Data Access asset. Providers must include all AWS KMS keys used to encrypt these shared S3
    objects."""


class S3DataAccessAssetDict(TypedDict):
    bucket: str
    key_prefixes: NotRequired[list[str]]
    keys: NotRequired[list[str]]
    s3_access_point_alias: NotRequired[str]
    s3_access_point_arn: NotRequired[str]
    kms_keys_to_grant: NotRequired[list[KmsKeyToGrantDict]]
