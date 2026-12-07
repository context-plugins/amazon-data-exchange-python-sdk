from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KmsKeyToGrant(SdkBaseModel):
    kms_key_arn: str = Field(alias="KmsKeyArn")
    """The AWS KMS CMK (Key Management System Customer Managed Key) used to encrypt S3 objects in the shared S3 Bucket.
    AWS Data exchange will create a KMS grant for each subscriber to allow them to access and decrypt their entitled
    data that is encrypted using this KMS key specified."""


class KmsKeyToGrantDict(TypedDict):
    kms_key_arn: str
