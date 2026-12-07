from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_lf_tag_policy import DatabaseLfTagPolicy, DatabaseLfTagPolicyDict
from .table_lf_tag_policy import TableLfTagPolicy, TableLfTagPolicyDict


class LfResourceDetails(SdkBaseModel):
    database: Optional[DatabaseLfTagPolicy] = Field(default=UNSET, alias="Database")
    table: Optional[TableLfTagPolicy] = Field(default=UNSET, alias="Table")


class LfResourceDetailsDict(TypedDict):
    database: NotRequired[DatabaseLfTagPolicyDict]
    table: NotRequired[TableLfTagPolicyDict]
