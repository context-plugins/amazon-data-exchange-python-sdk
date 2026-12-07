from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lf_tag import LfTag, LfTagDict


class TableLfTagPolicy(SdkBaseModel):
    expression: list[LfTag] = Field(alias="Expression")
    """A list of LF-tag conditions that apply to table resources."""


class TableLfTagPolicyDict(TypedDict):
    expression: list[LfTagDict]
