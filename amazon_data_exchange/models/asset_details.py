from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_gateway_api_asset import ApiGatewayApiAsset, ApiGatewayApiAssetDict
from .lake_formation_data_permission_asset import LakeFormationDataPermissionAsset, LakeFormationDataPermissionAssetDict
from .redshift_data_share_asset import RedshiftDataShareAsset, RedshiftDataShareAssetDict
from .s3_data_access_asset import S3DataAccessAsset, S3DataAccessAssetDict
from .s3_snapshot_asset import S3SnapshotAsset, S3SnapshotAssetDict


class AssetDetails(SdkBaseModel):
    s3_snapshot_asset: Optional[S3SnapshotAsset] = Field(default=UNSET, alias="S3SnapshotAsset")
    redshift_data_share_asset: Optional[RedshiftDataShareAsset] = Field(default=UNSET, alias="RedshiftDataShareAsset")
    api_gateway_api_asset: Optional[ApiGatewayApiAsset] = Field(default=UNSET, alias="ApiGatewayApiAsset")
    s3_data_access_asset: Optional[S3DataAccessAsset] = Field(default=UNSET, alias="S3DataAccessAsset")
    lake_formation_data_permission_asset: Optional[LakeFormationDataPermissionAsset] = Field(
        default=UNSET, alias="LakeFormationDataPermissionAsset"
    )


class AssetDetailsDict(TypedDict):
    s3_snapshot_asset: NotRequired[S3SnapshotAssetDict]
    redshift_data_share_asset: NotRequired[RedshiftDataShareAssetDict]
    api_gateway_api_asset: NotRequired[ApiGatewayApiAssetDict]
    s3_data_access_asset: NotRequired[S3DataAccessAssetDict]
    lake_formation_data_permission_asset: NotRequired[LakeFormationDataPermissionAssetDict]
