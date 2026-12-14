# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS IAM CredentialBroker"
prefix = "credentialbroker"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


Authorize = Action("Authorize")
Callback = Action("Callback")
CompleteOAuthSessionBinding = Action("CompleteOAuthSessionBinding")
CreateCredentialProvider = Action("CreateCredentialProvider")
CreateCredentialProviderPool = Action("CreateCredentialProviderPool")
DeleteCredentialProvider = Action("DeleteCredentialProvider")
DeleteCredentialProviderPool = Action("DeleteCredentialProviderPool")
GetApiKey = Action("GetApiKey")
GetCredentialProvider = Action("GetCredentialProvider")
GetCredentialProviderPool = Action("GetCredentialProviderPool")
GetOAuthToken = Action("GetOAuthToken")
ListCredentialProviderPools = Action("ListCredentialProviderPools")
ListCredentialProviders = Action("ListCredentialProviders")
ListTagsForResource = Action("ListTagsForResource")
StartOAuthSession = Action("StartOAuthSession")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateCredentialProvider = Action("UpdateCredentialProvider")
UpdateCredentialProviderPool = Action("UpdateCredentialProviderPool")
