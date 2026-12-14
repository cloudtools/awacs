# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS IAM CODA"
prefix = "coda"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcceptDelegation = Action("AcceptDelegation")
AcceptDelegationRenewal = Action("AcceptDelegationRenewal")
AssociateCapabilityGrant = Action("AssociateCapabilityGrant")
CancelDelegation = Action("CancelDelegation")
CreateAccessGroup = Action("CreateAccessGroup")
CreateCapability = Action("CreateCapability")
CreateDelegation = Action("CreateDelegation")
CreateDelegationRenewal = Action("CreateDelegationRenewal")
CreatePackage = Action("CreatePackage")
DeleteAccessGroup = Action("DeleteAccessGroup")
DeleteCapability = Action("DeleteCapability")
DeletePackage = Action("DeletePackage")
DisassociateCapabilityGrant = Action("DisassociateCapabilityGrant")
GetAccessGroup = Action("GetAccessGroup")
GetAccessGroupPolicy = Action("GetAccessGroupPolicy")
GetCapability = Action("GetCapability")
GetCapabilityGrant = Action("GetCapabilityGrant")
GetDelegation = Action("GetDelegation")
GetLinkedAccount = Action("GetLinkedAccount")
GetPackage = Action("GetPackage")
GetSettings = Action("GetSettings")
ListAccessGroups = Action("ListAccessGroups")
ListCapabilities = Action("ListCapabilities")
ListCapabilityGrants = Action("ListCapabilityGrants")
ListDelegations = Action("ListDelegations")
ListLinkedAccounts = Action("ListLinkedAccounts")
ListPackages = Action("ListPackages")
ListTagsForResource = Action("ListTagsForResource")
PutAccessGroupPolicy = Action("PutAccessGroupPolicy")
RejectDelegation = Action("RejectDelegation")
RejectDelegationRenewal = Action("RejectDelegationRenewal")
RevokeDelegation = Action("RevokeDelegation")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAccessGroup = Action("UpdateAccessGroup")
UpdateLinkedAccount = Action("UpdateLinkedAccount")
UpdateSettings = Action("UpdateSettings")
