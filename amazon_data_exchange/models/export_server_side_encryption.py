from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportServerSideEncryption(SdkBaseModel):
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the AWS KMS key you want to use to encrypt the Amazon S3 objects. This
    parameter is required if you choose aws:kms as an encryption type."""

    type_: str = Field(alias="Type")
    """The type of server side encryption used for encrypting the objects in Amazon S3."""


class ExportServerSideEncryptionDict(TypedDict):
    kms_key_arn: NotRequired[str]
    type_: str
