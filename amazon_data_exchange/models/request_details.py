from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_s3_data_access_from_s3_bucket_request_details import (
    CreateS3DataAccessFromS3BucketRequestDetails,
    CreateS3DataAccessFromS3BucketRequestDetailsDict,
)
from .export_asset_to_signed_url_request_details import (
    ExportAssetToSignedUrlRequestDetails,
    ExportAssetToSignedUrlRequestDetailsDict,
)
from .export_assets_to_s3_request_details import ExportAssetsToS3RequestDetails, ExportAssetsToS3RequestDetailsDict
from .export_revisions_to_s3_request_details import (
    ExportRevisionsToS3RequestDetails,
    ExportRevisionsToS3RequestDetailsDict,
)
from .import_asset_from_api_gateway_api_request_details import (
    ImportAssetFromApiGatewayApiRequestDetails,
    ImportAssetFromApiGatewayApiRequestDetailsDict,
)
from .import_asset_from_signed_url_request_details import (
    ImportAssetFromSignedUrlRequestDetails,
    ImportAssetFromSignedUrlRequestDetailsDict,
)
from .import_assets_from_lake_formation_tag_policy_request_details import (
    ImportAssetsFromLakeFormationTagPolicyRequestDetails,
    ImportAssetsFromLakeFormationTagPolicyRequestDetailsDict,
)
from .import_assets_from_redshift_data_shares_request_details import (
    ImportAssetsFromRedshiftDataSharesRequestDetails,
    ImportAssetsFromRedshiftDataSharesRequestDetailsDict,
)
from .import_assets_from_s3_request_details import (
    ImportAssetsFromS3RequestDetails,
    ImportAssetsFromS3RequestDetailsDict,
)


class RequestDetails(SdkBaseModel):
    export_asset_to_signed_url: Optional[ExportAssetToSignedUrlRequestDetails] = Field(
        default=UNSET, alias="ExportAssetToSignedUrl"
    )
    export_assets_to_s3: Optional[ExportAssetsToS3RequestDetails] = Field(default=UNSET, alias="ExportAssetsToS3")
    export_revisions_to_s3: Optional[ExportRevisionsToS3RequestDetails] = Field(
        default=UNSET, alias="ExportRevisionsToS3"
    )
    import_asset_from_signed_url: Optional[ImportAssetFromSignedUrlRequestDetails] = Field(
        default=UNSET, alias="ImportAssetFromSignedUrl"
    )
    import_assets_from_s3: Optional[ImportAssetsFromS3RequestDetails] = Field(default=UNSET, alias="ImportAssetsFromS3")
    import_assets_from_redshift_data_shares: Optional[ImportAssetsFromRedshiftDataSharesRequestDetails] = Field(
        default=UNSET, alias="ImportAssetsFromRedshiftDataShares"
    )
    import_asset_from_api_gateway_api: Optional[ImportAssetFromApiGatewayApiRequestDetails] = Field(
        default=UNSET, alias="ImportAssetFromApiGatewayApi"
    )
    create_s3_data_access_from_s3_bucket: Optional[CreateS3DataAccessFromS3BucketRequestDetails] = Field(
        default=UNSET, alias="CreateS3DataAccessFromS3Bucket"
    )
    import_assets_from_lake_formation_tag_policy: Optional[
        ImportAssetsFromLakeFormationTagPolicyRequestDetails
    ] = Field(default=UNSET, alias="ImportAssetsFromLakeFormationTagPolicy")


class RequestDetailsDict(TypedDict):
    export_asset_to_signed_url: NotRequired[ExportAssetToSignedUrlRequestDetailsDict]
    export_assets_to_s3: NotRequired[ExportAssetsToS3RequestDetailsDict]
    export_revisions_to_s3: NotRequired[ExportRevisionsToS3RequestDetailsDict]
    import_asset_from_signed_url: NotRequired[ImportAssetFromSignedUrlRequestDetailsDict]
    import_assets_from_s3: NotRequired[ImportAssetsFromS3RequestDetailsDict]
    import_assets_from_redshift_data_shares: NotRequired[ImportAssetsFromRedshiftDataSharesRequestDetailsDict]
    import_asset_from_api_gateway_api: NotRequired[ImportAssetFromApiGatewayApiRequestDetailsDict]
    create_s3_data_access_from_s3_bucket: NotRequired[CreateS3DataAccessFromS3BucketRequestDetailsDict]
    import_assets_from_lake_formation_tag_policy: NotRequired[ImportAssetsFromLakeFormationTagPolicyRequestDetailsDict]
