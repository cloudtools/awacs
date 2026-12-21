# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Q"
prefix = "q"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssignSeats = Action("AssignSeats")
AssociateConnectorResource = Action("AssociateConnectorResource")
AssociateCrewAccess = Action("AssociateCrewAccess")
AssociateEnterpriseManagementResource = Action("AssociateEnterpriseManagementResource")
AssociateLoginDomain = Action("AssociateLoginDomain")
BatchDescribeGroups = Action("BatchDescribeGroups")
BatchDescribeUsers = Action("BatchDescribeUsers")
BatchGetGroups = Action("BatchGetGroups")
BatchGetUsers = Action("BatchGetUsers")
CreateArtifact = Action("CreateArtifact")
CreateAssignment = Action("CreateAssignment")
CreateAuthGrant = Action("CreateAuthGrant")
CreateCrewApiKey = Action("CreateCrewApiKey")
CreateCrewIdentity = Action("CreateCrewIdentity")
CreateEnterpriseManagementResource = Action("CreateEnterpriseManagementResource")
CreateOAuthAppConnection = Action("CreateOAuthAppConnection")
CreatePlugin = Action("CreatePlugin")
CreatePrivateConnection = Action("CreatePrivateConnection")
CreateScimAccessToken = Action("CreateScimAccessToken")
CreateVpcConnection = Action("CreateVpcConnection")
DeleteAssignment = Action("DeleteAssignment")
DeleteConversation = Action("DeleteConversation")
DeleteCrewApiKey = Action("DeleteCrewApiKey")
DeleteCrewIdentity = Action("DeleteCrewIdentity")
DeleteEnterpriseManagementResource = Action("DeleteEnterpriseManagementResource")
DeleteEnterpriseManagementResourceDraft = Action(
    "DeleteEnterpriseManagementResourceDraft"
)
DeleteEnterpriseManagementResourceFile = Action(
    "DeleteEnterpriseManagementResourceFile"
)
DeleteOAuthAppConnection = Action("DeleteOAuthAppConnection")
DeletePlugin = Action("DeletePlugin")
DeletePrivateConnection = Action("DeletePrivateConnection")
DeleteScimAccessToken = Action("DeleteScimAccessToken")
DeleteSeats = Action("DeleteSeats")
DeleteVpcConnection = Action("DeleteVpcConnection")
DisassociateCrewAccess = Action("DisassociateCrewAccess")
DisassociateEnterpriseManagementResource = Action(
    "DisassociateEnterpriseManagementResource"
)
DisassociateLoginDomain = Action("DisassociateLoginDomain")
DiscoverVpc = Action("DiscoverVpc")
GenerateCodeFromCommands = Action("GenerateCodeFromCommands")
GenerateCodeRecommendations = Action("GenerateCodeRecommendations")
GetArtifact = Action("GetArtifact")
GetArtifactActionResult = Action("GetArtifactActionResult")
GetConnector = Action("GetConnector")
GetConversation = Action("GetConversation")
GetCrewIdentity = Action("GetCrewIdentity")
GetEffectiveEnterpriseManagementResource = Action(
    "GetEffectiveEnterpriseManagementResource"
)
GetEnterpriseManagementResource = Action("GetEnterpriseManagementResource")
GetEnterpriseManagementResourceFile = Action("GetEnterpriseManagementResourceFile")
GetIdentityMetadata = Action("GetIdentityMetadata")
GetPaymentModelEligibility = Action("GetPaymentModelEligibility")
GetPlugin = Action("GetPlugin")
GetPrivateConnection = Action("GetPrivateConnection")
GetPrivateConnectionOptions = Action("GetPrivateConnectionOptions")
GetTroubleshootingResults = Action("GetTroubleshootingResults")
GetVpcConnection = Action("GetVpcConnection")
ListAssignments = Action("ListAssignments")
ListConversations = Action("ListConversations")
ListCreditPurchases = Action("ListCreditPurchases")
ListCrewAccess = Action("ListCrewAccess")
ListCrewApiKeys = Action("ListCrewApiKeys")
ListCrewIdentities = Action("ListCrewIdentities")
ListDashboardMetrics = Action("ListDashboardMetrics")
ListEnterpriseManagementResourceFiles = Action("ListEnterpriseManagementResourceFiles")
ListEnterpriseManagementResourceRevisions = Action(
    "ListEnterpriseManagementResourceRevisions"
)
ListEnterpriseManagementResources = Action("ListEnterpriseManagementResources")
ListGroups = Action("ListGroups")
ListLoginDomains = Action("ListLoginDomains")
ListPluginProviders = Action("ListPluginProviders")
ListPlugins = Action("ListPlugins")
ListPrivateConnections = Action("ListPrivateConnections")
ListScimAccessTokens = Action("ListScimAccessTokens")
ListTagsForResource = Action("ListTagsForResource")
ListUsageLimits = Action("ListUsageLimits")
ListUsers = Action("ListUsers")
ListVpcConnections = Action("ListVpcConnections")
PassRequest = Action("PassRequest")
PerformArtifactAction = Action("PerformArtifactAction")
PublishEnterpriseManagementResource = Action("PublishEnterpriseManagementResource")
PurchaseCredits = Action("PurchaseCredits")
PutEnterpriseManagementResourceFiles = Action("PutEnterpriseManagementResourceFiles")
RejectConnector = Action("RejectConnector")
RestoreEnterpriseManagementResource = Action("RestoreEnterpriseManagementResource")
RotateCrewApiKey = Action("RotateCrewApiKey")
SendEvent = Action("SendEvent")
SendMessage = Action("SendMessage")
SetUsageLimit = Action("SetUsageLimit")
StartConversation = Action("StartConversation")
StartTroubleshootingAnalysis = Action("StartTroubleshootingAnalysis")
StartTroubleshootingResolutionExplanation = Action(
    "StartTroubleshootingResolutionExplanation"
)
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAssignment = Action("UpdateAssignment")
UpdateAuthGrant = Action("UpdateAuthGrant")
UpdateConversation = Action("UpdateConversation")
UpdateCrewIdentity = Action("UpdateCrewIdentity")
UpdateCrewWorkloadIdentity = Action("UpdateCrewWorkloadIdentity")
UpdateEnterpriseManagementResource = Action("UpdateEnterpriseManagementResource")
UpdateOAuthAppConnection = Action("UpdateOAuthAppConnection")
UpdatePlugin = Action("UpdatePlugin")
UpdatePrivateConnectionCertificate = Action("UpdatePrivateConnectionCertificate")
UpdateTroubleshootingCommandResult = Action("UpdateTroubleshootingCommandResult")
UsePlugin = Action("UsePlugin")
ValidateEnterpriseManagementResource = Action("ValidateEnterpriseManagementResource")
VerifyOAuthAppConnection = Action("VerifyOAuthAppConnection")
