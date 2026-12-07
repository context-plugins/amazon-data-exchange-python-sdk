from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lf_tag import LfTag, LfTagDict


class DatabaseLfTagPolicy(SdkBaseModel):
    expression: list[LfTag] = Field(alias="Expression")
    """A list of LF-tag conditions that apply to database resources."""


class DatabaseLfTagPolicyDict(TypedDict):
    expression: list[LfTagDict]
