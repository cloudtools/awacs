# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Agent Registry"
prefix = "agent-registry"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssociatePublisher = Action("AssociatePublisher")
CompleteRegistryRecordTokenAuth = Action("CompleteRegistryRecordTokenAuth")
CreatePublisher = Action("CreatePublisher")
CreateRegistry = Action("CreateRegistry")
CreateRegistryRecord = Action("CreateRegistryRecord")
DeletePublisher = Action("DeletePublisher")
DeleteRegistry = Action("DeleteRegistry")
DeleteRegistryRecord = Action("DeleteRegistryRecord")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DisassociatePublisher = Action("DisassociatePublisher")
GetDiscoverableRegistryRecord = Action("GetDiscoverableRegistryRecord")
GetPublisher = Action("GetPublisher")
GetRegistry = Action("GetRegistry")
GetRegistryRecord = Action("GetRegistryRecord")
GetResourcePolicy = Action("GetResourcePolicy")
InvokeRegistryMcp = Action("InvokeRegistryMcp")
ListDiscoverableRegistryRecords = Action("ListDiscoverableRegistryRecords")
ListPublisherAssociations = Action("ListPublisherAssociations")
ListPublishers = Action("ListPublishers")
ListRegistries = Action("ListRegistries")
ListRegistryRecords = Action("ListRegistryRecords")
ListTagsForResource = Action("ListTagsForResource")
PutRecordVisibilityConfiguration = Action("PutRecordVisibilityConfiguration")
PutResourcePolicy = Action("PutResourcePolicy")
QuarantineRegisteredWorkload = Action("QuarantineRegisteredWorkload")
SearchDiscoverableRegistryRecords = Action("SearchDiscoverableRegistryRecords")
SubmitRegistryRecordForApproval = Action("SubmitRegistryRecordForApproval")
TagResource = Action("TagResource")
UnquarantineRegisteredWorkload = Action("UnquarantineRegisteredWorkload")
UntagResource = Action("UntagResource")
UpdatePublisherAssociationApprovalStatus = Action(
    "UpdatePublisherAssociationApprovalStatus"
)
UpdateRegistry = Action("UpdateRegistry")
UpdateRegistryRecord = Action("UpdateRegistryRecord")
UpdateRegistryRecordStatus = Action("UpdateRegistryRecordStatus")
ValidatePublisher = Action("ValidatePublisher")
