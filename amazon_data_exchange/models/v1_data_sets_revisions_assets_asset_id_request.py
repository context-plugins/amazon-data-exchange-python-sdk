from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1DataSetsRevisionsAssetsAssetIdRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When
    exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon
    API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is
    used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in the
    LF-tag policy" or "Table(s) included in LF-tag policy" are used as the name."""


class V1DataSetsRevisionsAssetsAssetIdRequestDict(TypedDict):
    name: str
