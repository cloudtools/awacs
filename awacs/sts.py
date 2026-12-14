# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Security Token Service"
prefix = "sts"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssumeRole = Action("AssumeRole")
AssumeRoleWithSAML = Action("AssumeRoleWithSAML")
AssumeRoleWithWebIdentity = Action("AssumeRoleWithWebIdentity")
AssumeRoot = Action("AssumeRoot")
DecodeAuthorizationMessage = Action("DecodeAuthorizationMessage")
GetAccessKeyInfo = Action("GetAccessKeyInfo")
GetCallerIdentity = Action("GetCallerIdentity")
GetCertificate = Action("GetCertificate")
GetDelegatedAccessToken = Action("GetDelegatedAccessToken")
GetFederationToken = Action("GetFederationToken")
GetScopedCredentials = Action("GetScopedCredentials")
GetServiceBearerToken = Action("GetServiceBearerToken")
GetSessionToken = Action("GetSessionToken")
GetTrustBundles = Action("GetTrustBundles")
GetWebIdentityToken = Action("GetWebIdentityToken")
IssueWorkloadIdentityContext = Action("IssueWorkloadIdentityContext")
SetContext = Action("SetContext")
SetSourceIdentity = Action("SetSourceIdentity")
SetWebIdentityTokenScope = Action("SetWebIdentityTokenScope")
TagGetWebIdentityToken = Action("TagGetWebIdentityToken")
TagSession = Action("TagSession")
