# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Backup External"
prefix = "backup-external"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AppliancePlatform = Action("AppliancePlatform")
AssociateDisk = Action("AssociateDisk")
CreateAppliance = Action("CreateAppliance")
CreateResourceProvider = Action("CreateResourceProvider")
DeleteAppliance = Action("DeleteAppliance")
DeleteNode = Action("DeleteNode")
DeleteResourceProvider = Action("DeleteResourceProvider")
DeleteResourceTarget = Action("DeleteResourceTarget")
GetActivationCredentials = Action("GetActivationCredentials")
GetAgentDownload = Action("GetAgentDownload")
GetAgentUpgradeSettings = Action("GetAgentUpgradeSettings")
GetAppliance = Action("GetAppliance")
GetApplianceSizingRecommendation = Action("GetApplianceSizingRecommendation")
GetNode = Action("GetNode")
GetResourceProvider = Action("GetResourceProvider")
GetResourceTarget = Action("GetResourceTarget")
ListAppliances = Action("ListAppliances")
ListDisks = Action("ListDisks")
ListNodes = Action("ListNodes")
ListResourceProviders = Action("ListResourceProviders")
ListResourceTargets = Action("ListResourceTargets")
ListTags = Action("ListTags")
PutAgentUpgradeSettings = Action("PutAgentUpgradeSettings")
StartBackupJob = Action("StartBackupJob")
StartCopyJob = Action("StartCopyJob")
StartResourceProviderAgentUpgrade = Action("StartResourceProviderAgentUpgrade")
StartResourceProviderMigration = Action("StartResourceProviderMigration")
StartResourceProviderSync = Action("StartResourceProviderSync")
StartRestoreJob = Action("StartRestoreJob")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAppliance = Action("UpdateAppliance")
UpdateResourceProvider = Action("UpdateResourceProvider")
UpdateResourceTarget = Action("UpdateResourceTarget")
VerifyNodes = Action("VerifyNodes")
