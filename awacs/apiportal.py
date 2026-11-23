# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS API Portal"
prefix = "apiportal"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssociateManagedApis = Action("AssociateManagedApis")
CreateManagedApi = Action("CreateManagedApi")
CreatePortal = Action("CreatePortal")
CreatePortalPreview = Action("CreatePortalPreview")
CreateProduct = Action("CreateProduct")
CreateProductApiPage = Action("CreateProductApiPage")
CreateProductPage = Action("CreateProductPage")
DeleteDiscoveryConfiguration = Action("DeleteDiscoveryConfiguration")
DeleteManagedApi = Action("DeleteManagedApi")
DeleteOrganizationDiscoveryConfiguration = Action(
    "DeleteOrganizationDiscoveryConfiguration"
)
DeletePortal = Action("DeletePortal")
DeleteProduct = Action("DeleteProduct")
DeleteProductApiPage = Action("DeleteProductApiPage")
DeleteProductPage = Action("DeleteProductPage")
DeleteProductSharingPolicy = Action("DeleteProductSharingPolicy")
DisassociateManagedApis = Action("DisassociateManagedApis")
GetApiInventoryItem = Action("GetApiInventoryItem")
GetDiscoveryConfiguration = Action("GetDiscoveryConfiguration")
GetManagedApi = Action("GetManagedApi")
GetOrganizationDiscoveryConfiguration = Action("GetOrganizationDiscoveryConfiguration")
GetPortal = Action("GetPortal")
GetProduct = Action("GetProduct")
GetProductApiPage = Action("GetProductApiPage")
GetProductPage = Action("GetProductPage")
GetProductSharingPolicy = Action("GetProductSharingPolicy")
ListApiInventoryItems = Action("ListApiInventoryItems")
ListDiscoveryStatuses = Action("ListDiscoveryStatuses")
ListManagedApiEvents = Action("ListManagedApiEvents")
ListManagedApis = Action("ListManagedApis")
ListPortals = Action("ListPortals")
ListProductApiPages = Action("ListProductApiPages")
ListProductPages = Action("ListProductPages")
ListProducts = Action("ListProducts")
ListTagsForResource = Action("ListTagsForResource")
PutDiscoveryConfiguration = Action("PutDiscoveryConfiguration")
PutOrganizationDiscoveryConfiguration = Action("PutOrganizationDiscoveryConfiguration")
PutProductSharingPolicy = Action("PutProductSharingPolicy")
StartDiscovery = Action("StartDiscovery")
StopDiscovery = Action("StopDiscovery")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdatePortal = Action("UpdatePortal")
UpdatePortalPublishStatus = Action("UpdatePortalPublishStatus")
UpdateProduct = Action("UpdateProduct")
UpdateProductApiPage = Action("UpdateProductApiPage")
UpdateProductPage = Action("UpdateProductPage")
