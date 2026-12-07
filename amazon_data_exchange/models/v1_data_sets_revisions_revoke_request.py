from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1DataSetsRevisionsRevokeRequest(SdkBaseModel):
    revocation_comment: str = Field(alias="RevocationComment")
    """A required comment to inform subscribers of the reason their access to the revision was revoked."""


class V1DataSetsRevisionsRevokeRequestDict(TypedDict):
    revocation_comment: str
