from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_s3_data_access_from_s3_bucket_response_details import (
    CreateS3DataAccessFromS3BucketResponseDetails,
    CreateS3DataAccessFromS3BucketResponseDetailsDict,
)
from .export_asset_to_signed_url_response_details import (
    ExportAssetToSignedUrlResponseDetails,
    ExportAssetToSignedUrlResponseDetailsDict,
)
from .export_assets_to_s3_response_details import ExportAssetsToS3ResponseDetails, ExportAssetsToS3ResponseDetailsDict
from .export_revisions_to_s3_response_details import (
    ExportRevisionsToS3ResponseDetails,
    ExportRevisionsToS3ResponseDetailsDict,
)
from .import_asset_from_api_gateway_api_response_details import (
    ImportAssetFromApiGatewayApiResponseDetails,
    ImportAssetFromApiGatewayApiResponseDetailsDict,
)
from .import_asset_from_signed_url_response_details import (
    ImportAssetFromSignedUrlResponseDetails,
    ImportAssetFromSignedUrlResponseDetailsDict,
)
from .import_assets_from_lake_formation_tag_policy_response_details import (
    ImportAssetsFromLakeFormationTagPolicyResponseDetails,
    ImportAssetsFromLakeFormationTagPolicyResponseDetailsDict,
)
from .import_assets_from_redshift_data_shares_response_details import (
    ImportAssetsFromRedshiftDataSharesResponseDetails,
    ImportAssetsFromRedshiftDataSharesResponseDetailsDict,
)
from .import_assets_from_s3_response_details import (
    ImportAssetsFromS3ResponseDetails,
    ImportAssetsFromS3ResponseDetailsDict,
)


class ResponseDetails(SdkBaseModel):
    export_asset_to_signed_url: Optional[ExportAssetToSignedUrlResponseDetails] = Field(
        default=UNSET, alias="ExportAssetToSignedUrl"
    )
    export_assets_to_s3: Optional[ExportAssetsToS3ResponseDetails] = Field(default=UNSET, alias="ExportAssetsToS3")
    export_revisions_to_s3: Optional[ExportRevisionsToS3ResponseDetails] = Field(
        default=UNSET, alias="ExportRevisionsToS3"
    )
    import_asset_from_signed_url: Optional[ImportAssetFromSignedUrlResponseDetails] = Field(
        default=UNSET, alias="ImportAssetFromSignedUrl"
    )
    import_assets_from_s3: Optional[ImportAssetsFromS3ResponseDetails] = Field(
        default=UNSET, alias="ImportAssetsFromS3"
    )
    import_assets_from_redshift_data_shares: Optional[ImportAssetsFromRedshiftDataSharesResponseDetails] = Field(
        default=UNSET, alias="ImportAssetsFromRedshiftDataShares"
    )
    import_asset_from_api_gateway_api: Optional[ImportAssetFromApiGatewayApiResponseDetails] = Field(
        default=UNSET, alias="ImportAssetFromApiGatewayApi"
    )
    create_s3_data_access_from_s3_bucket: Optional[CreateS3DataAccessFromS3BucketResponseDetails] = Field(
        default=UNSET, alias="CreateS3DataAccessFromS3Bucket"
    )
    import_assets_from_lake_formation_tag_policy: Optional[
        ImportAssetsFromLakeFormationTagPolicyResponseDetails
    ] = Field(default=UNSET, alias="ImportAssetsFromLakeFormationTagPolicy")


class ResponseDetailsDict(TypedDict):
    export_asset_to_signed_url: NotRequired[ExportAssetToSignedUrlResponseDetailsDict]
    export_assets_to_s3: NotRequired[ExportAssetsToS3ResponseDetailsDict]
    export_revisions_to_s3: NotRequired[ExportRevisionsToS3ResponseDetailsDict]
    import_asset_from_signed_url: NotRequired[ImportAssetFromSignedUrlResponseDetailsDict]
    import_assets_from_s3: NotRequired[ImportAssetsFromS3ResponseDetailsDict]
    import_assets_from_redshift_data_shares: NotRequired[ImportAssetsFromRedshiftDataSharesResponseDetailsDict]
    import_asset_from_api_gateway_api: NotRequired[ImportAssetFromApiGatewayApiResponseDetailsDict]
    create_s3_data_access_from_s3_bucket: NotRequired[CreateS3DataAccessFromS3BucketResponseDetailsDict]
    import_assets_from_lake_formation_tag_policy: NotRequired[ImportAssetsFromLakeFormationTagPolicyResponseDetailsDict]
