from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_key_to_grant import KmsKeyToGrant, KmsKeyToGrantDict


class S3DataAccessAssetSourceEntry(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The Amazon S3 bucket used for hosting shared data in the Amazon S3 data access."""

    key_prefixes: Optional[list[str]] = Field(default=UNSET, alias="KeyPrefixes")
    """Organizes Amazon S3 asset key prefixes stored in an Amazon S3 bucket."""

    keys: Optional[list[str]] = Field(default=UNSET, alias="Keys")
    """The keys used to create the Amazon S3 data access."""

    kms_keys_to_grant: Optional[list[KmsKeyToGrant]] = Field(default=UNSET, alias="KmsKeysToGrant")
    """List of AWS KMS CMKs (Key Management System Customer Managed Keys) and ARNs used to encrypt S3 objects being
    shared in this S3 Data Access asset."""


class S3DataAccessAssetSourceEntryDict(TypedDict):
    bucket: str
    key_prefixes: NotRequired[list[str]]
    keys: NotRequired[list[str]]
    kms_keys_to_grant: NotRequired[list[KmsKeyToGrantDict]]
