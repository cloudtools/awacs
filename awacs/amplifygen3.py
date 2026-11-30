# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Amplify Gen 3"
prefix = "amplifygen3"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcceptForkPullRequestDeployment = Action("AcceptForkPullRequestDeployment")
AllowVendedLogDeliveryForResource = Action("AllowVendedLogDeliveryForResource")
AssociateWebACL = Action("AssociateWebACL")
CancelGradualRollout = Action("CancelGradualRollout")
Connect = Action("Connect")
CreateApp = Action("CreateApp")
CreateDeployment = Action("CreateDeployment")
CreateDomainAssociation = Action("CreateDomainAssociation")
CreateEnvironment = Action("CreateEnvironment")
CreateIntegrationConfiguration = Action("CreateIntegrationConfiguration")
CreateIntegrationConnection = Action("CreateIntegrationConnection")
CreateNetworkConnector = Action("CreateNetworkConnector")
CreateSourceUpload = Action("CreateSourceUpload")
DeleteAlias = Action("DeleteAlias")
DeleteApp = Action("DeleteApp")
DeleteBackendFromApp = Action("DeleteBackendFromApp")
DeleteBranch = Action("DeleteBranch")
DeleteDeployment = Action("DeleteDeployment")
DeleteDomainAssociation = Action("DeleteDomainAssociation")
DeleteEnvironment = Action("DeleteEnvironment")
DeleteEnvironmentVariables = Action("DeleteEnvironmentVariables")
DeleteGitConnection = Action("DeleteGitConnection")
DeleteIdentityProviderConfig = Action("DeleteIdentityProviderConfig")
DeleteIntegrationConfiguration = Action("DeleteIntegrationConfiguration")
DeleteIntegrationConnection = Action("DeleteIntegrationConnection")
DeleteNetworkConnector = Action("DeleteNetworkConnector")
DeleteSourceUpload = Action("DeleteSourceUpload")
DisableAccessControl = Action("DisableAccessControl")
DisassociateWebACL = Action("DisassociateWebACL")
EnableAccessControl = Action("EnableAccessControl")
GetAccessControl = Action("GetAccessControl")
GetAlias = Action("GetAlias")
GetApiKey = Action("GetApiKey")
GetApp = Action("GetApp")
GetBranch = Action("GetBranch")
GetDeployment = Action("GetDeployment")
GetDomainAssociation = Action("GetDomainAssociation")
GetDomainConnectUrl = Action("GetDomainConnectUrl")
GetEnvironment = Action("GetEnvironment")
GetEnvironmentsForNetworkConnector = Action("GetEnvironmentsForNetworkConnector")
GetFile = Action("GetFile")
GetFolder = Action("GetFolder")
GetIdentityProviderConfig = Action("GetIdentityProviderConfig")
GetIntegrationConfiguration = Action("GetIntegrationConfiguration")
GetIntegrationConnection = Action("GetIntegrationConnection")
GetNetworkConnector = Action("GetNetworkConnector")
GetRestoreWindow = Action("GetRestoreWindow")
GetSourceUpload = Action("GetSourceUpload")
GetWebACLForResource = Action("GetWebACLForResource")
ListAccessControls = Action("ListAccessControls")
ListAliases = Action("ListAliases")
ListApiKeys = Action("ListApiKeys")
ListApps = Action("ListApps")
ListBranches = Action("ListBranches")
ListDeploymentsForApp = Action("ListDeploymentsForApp")
ListDeploymentsForEnvironment = Action("ListDeploymentsForEnvironment")
ListDomainAssociationsForAccount = Action("ListDomainAssociationsForAccount")
ListDomainAssociationsForApp = Action("ListDomainAssociationsForApp")
ListEnvironmentVariables = Action("ListEnvironmentVariables")
ListEnvironments = Action("ListEnvironments")
ListGitBranches = Action("ListGitBranches")
ListGitConnections = Action("ListGitConnections")
ListIntegrationConfigurations = Action("ListIntegrationConfigurations")
ListIntegrationConnections = Action("ListIntegrationConnections")
ListIntegrationTypes = Action("ListIntegrationTypes")
ListNetworkConnectors = Action("ListNetworkConnectors")
ListPlanViolations = Action("ListPlanViolations")
ListRepositories = Action("ListRepositories")
ListResourcesForWebACL = Action("ListResourcesForWebACL")
ListSourceUploads = Action("ListSourceUploads")
ListTagsForResource = Action("ListTagsForResource")
PutEnvironmentVariables = Action("PutEnvironmentVariables")
PutIdentityProviderConfig = Action("PutIdentityProviderConfig")
ResetCache = Action("ResetCache")
RestoreBranch = Action("RestoreBranch")
ResumeBackend = Action("ResumeBackend")
RevokeApiKey = Action("RevokeApiKey")
RotateIdentityProviderSecret = Action("RotateIdentityProviderSecret")
StartAuthorizationFlow = Action("StartAuthorizationFlow")
StartCacheRevalidation = Action("StartCacheRevalidation")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAccessControl = Action("UpdateAccessControl")
UpdateAliasRouting = Action("UpdateAliasRouting")
UpdateApp = Action("UpdateApp")
UpdateDomainAssociation = Action("UpdateDomainAssociation")
UpdateEnvironment = Action("UpdateEnvironment")
UpdateIntegrationConfiguration = Action("UpdateIntegrationConfiguration")
UpdateNetworkConnector = Action("UpdateNetworkConnector")
