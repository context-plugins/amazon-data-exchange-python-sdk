from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1DataSetsRequest(SdkBaseModel):
    asset_type: str = Field(alias="AssetType")
    """The type of asset that is added to a data set."""

    description: str = Field(alias="Description")
    """A description for the data set. This value can be up to 16,348 characters long."""

    name: str = Field(alias="Name")
    """The name of the data set."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A data set tag is an optional label that you can assign to a data set when you create it. Each tag consists of a
    key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control
    in IAM policies to control access to these data sets and revisions."""


class V1DataSetsRequestDict(TypedDict):
    asset_type: str
    description: str
    name: str
    tags: NotRequired[dict[str, str]]
