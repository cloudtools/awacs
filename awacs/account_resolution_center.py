# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Account Resolution Center"
prefix = "account-resolution-center"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


BatchUpdateResourceDecision = Action("BatchUpdateResourceDecision")
CreateCase = Action("CreateCase")
GetAction = Action("GetAction")
GetResourceDeletion = Action("GetResourceDeletion")
GetResourceDiscovery = Action("GetResourceDiscovery")
ListActions = Action("ListActions")
ListAffectedResources = Action("ListAffectedResources")
ListCases = Action("ListCases")
ListDocuments = Action("ListDocuments")
ListResources = Action("ListResources")
StartAccountResolution = Action("StartAccountResolution")
StartResourceDeletion = Action("StartResourceDeletion")
StartResourceDiscovery = Action("StartResourceDiscovery")
UpdateResolution = Action("UpdateResolution")
