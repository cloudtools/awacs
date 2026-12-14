# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Elastic Container Registry Public"
prefix = "ecr-public"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssociateRepositories = Action("AssociateRepositories")
BatchCheckLayerAvailability = Action("BatchCheckLayerAvailability")
BatchDeleteImage = Action("BatchDeleteImage")
CompleteLayerUpload = Action("CompleteLayerUpload")
CreatePremiumRepository = Action("CreatePremiumRepository")
CreateRepository = Action("CreateRepository")
DeletePremiumRepository = Action("DeletePremiumRepository")
DeletePremiumRepositoryPolicy = Action("DeletePremiumRepositoryPolicy")
DeleteRepository = Action("DeleteRepository")
DeleteRepositoryPolicy = Action("DeleteRepositoryPolicy")
DescribeEntitledImageTags = Action("DescribeEntitledImageTags")
DescribeEntitledImages = Action("DescribeEntitledImages")
DescribeEntitledRepositories = Action("DescribeEntitledRepositories")
DescribeImageScanFindings = Action("DescribeImageScanFindings")
DescribeImageTags = Action("DescribeImageTags")
DescribeImages = Action("DescribeImages")
DescribePremiumRepositories = Action("DescribePremiumRepositories")
DescribeRegistries = Action("DescribeRegistries")
DescribeRepositories = Action("DescribeRepositories")
DisassociateRepositories = Action("DisassociateRepositories")
GetAuthorizationToken = Action("GetAuthorizationToken")
GetDownloadUrlForPublisherReport = Action("GetDownloadUrlForPublisherReport")
GetPremiumImage = Action("GetPremiumImage")
GetPremiumRepositoryCatalogData = Action("GetPremiumRepositoryCatalogData")
GetPremiumRepositoryPolicy = Action("GetPremiumRepositoryPolicy")
GetRegistryCatalogData = Action("GetRegistryCatalogData")
GetRepositoryCatalogData = Action("GetRepositoryCatalogData")
GetRepositoryPolicy = Action("GetRepositoryPolicy")
InitiateLayerUpload = Action("InitiateLayerUpload")
ListPublisherReports = Action("ListPublisherReports")
ListTagsForResource = Action("ListTagsForResource")
PutImage = Action("PutImage")
PutPremiumRepositoryCatalogData = Action("PutPremiumRepositoryCatalogData")
PutPremiumRepositoryProducts = Action("PutPremiumRepositoryProducts")
PutRegistryCatalogData = Action("PutRegistryCatalogData")
PutRepositoryCatalogData = Action("PutRepositoryCatalogData")
SetImageStatus = Action("SetImageStatus")
SetPremiumRepositoryPolicy = Action("SetPremiumRepositoryPolicy")
SetRepositoryPolicy = Action("SetRepositoryPolicy")
SetRepositoryState = Action("SetRepositoryState")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UploadLayerPart = Action("UploadLayerPart")
