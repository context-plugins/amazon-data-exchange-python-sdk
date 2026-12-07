from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lf_tag import LfTag, LfTagDict


class DatabaseLfTagPolicyAndPermissions(SdkBaseModel):
    expression: list[LfTag] = Field(alias="Expression")
    """A list of LF-tag conditions that apply to database resources."""

    permissions: list[str] = Field(alias="Permissions")
    """The permissions granted to subscribers on database resources."""


class DatabaseLfTagPolicyAndPermissionsDict(TypedDict):
    expression: list[LfTagDict]
    permissions: list[str]
