from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lf_tag import LfTag, LfTagDict


class TableLfTagPolicyAndPermissions(SdkBaseModel):
    expression: list[LfTag] = Field(alias="Expression")
    """A list of LF-tag conditions that apply to table resources."""

    permissions: list[str] = Field(alias="Permissions")
    """The permissions granted to subscribers on table resources."""


class TableLfTagPolicyAndPermissionsDict(TypedDict):
    expression: list[LfTagDict]
    permissions: list[str]
