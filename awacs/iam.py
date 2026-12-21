# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Identity and Access Management (IAM)"
prefix = "iam"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcceptDelegationRequest = Action("AcceptDelegationRequest")
AddClientIDToOpenIDConnectProvider = Action("AddClientIDToOpenIDConnectProvider")
AddRoleToInstanceProfile = Action("AddRoleToInstanceProfile")
AddUserToGroup = Action("AddUserToGroup")
AssociateDelegationRequest = Action("AssociateDelegationRequest")
AssociateWorkloadIdentityTemplate = Action("AssociateWorkloadIdentityTemplate")
AttachGroupPolicy = Action("AttachGroupPolicy")
AttachRolePolicy = Action("AttachRolePolicy")
AttachUserPolicy = Action("AttachUserPolicy")
ChangePassword = Action("ChangePassword")
CreateAccessKey = Action("CreateAccessKey")
CreateAccountAlias = Action("CreateAccountAlias")
CreateDelegationRequest = Action("CreateDelegationRequest")
CreateGroup = Action("CreateGroup")
CreateInstanceProfile = Action("CreateInstanceProfile")
CreateLoginProfile = Action("CreateLoginProfile")
CreateOpenIDConnectProvider = Action("CreateOpenIDConnectProvider")
CreatePolicy = Action("CreatePolicy")
CreatePolicyVersion = Action("CreatePolicyVersion")
CreateRole = Action("CreateRole")
CreateSAMLProvider = Action("CreateSAMLProvider")
CreateServiceLinkedRole = Action("CreateServiceLinkedRole")
CreateServiceSpecificCredential = Action("CreateServiceSpecificCredential")
CreateUser = Action("CreateUser")
CreateVirtualMFADevice = Action("CreateVirtualMFADevice")
CreateWorkloadIdentityProvider = Action("CreateWorkloadIdentityProvider")
CreateWorkloadIdentityProviderOutboundSigner = Action(
    "CreateWorkloadIdentityProviderOutboundSigner"
)
CreateWorkloadIdentityTemplate = Action("CreateWorkloadIdentityTemplate")
DeactivateMFADevice = Action("DeactivateMFADevice")
DeleteAccessKey = Action("DeleteAccessKey")
DeleteAccountAlias = Action("DeleteAccountAlias")
DeleteAccountPasswordPolicy = Action("DeleteAccountPasswordPolicy")
DeleteCloudFrontPublicKey = Action("DeleteCloudFrontPublicKey")
DeleteGroup = Action("DeleteGroup")
DeleteGroupPolicy = Action("DeleteGroupPolicy")
DeleteInstanceProfile = Action("DeleteInstanceProfile")
DeleteLoginProfile = Action("DeleteLoginProfile")
DeleteOpenIDConnectProvider = Action("DeleteOpenIDConnectProvider")
DeletePolicy = Action("DeletePolicy")
DeletePolicyVersion = Action("DeletePolicyVersion")
DeleteRole = Action("DeleteRole")
DeleteRolePermissionsBoundary = Action("DeleteRolePermissionsBoundary")
DeleteRolePolicy = Action("DeleteRolePolicy")
DeleteSAMLProvider = Action("DeleteSAMLProvider")
DeleteSSHPublicKey = Action("DeleteSSHPublicKey")
DeleteServerCertificate = Action("DeleteServerCertificate")
DeleteServiceLinkedRole = Action("DeleteServiceLinkedRole")
DeleteServiceSpecificCredential = Action("DeleteServiceSpecificCredential")
DeleteSigningCertificate = Action("DeleteSigningCertificate")
DeleteUser = Action("DeleteUser")
DeleteUserPermissionsBoundary = Action("DeleteUserPermissionsBoundary")
DeleteUserPolicy = Action("DeleteUserPolicy")
DeleteVirtualMFADevice = Action("DeleteVirtualMFADevice")
DeleteWorkloadIdentityProvider = Action("DeleteWorkloadIdentityProvider")
DeleteWorkloadIdentityProviderOutboundSigner = Action(
    "DeleteWorkloadIdentityProviderOutboundSigner"
)
DeleteWorkloadIdentityProviderResourcePolicy = Action(
    "DeleteWorkloadIdentityProviderResourcePolicy"
)
DeleteWorkloadIdentityTemplate = Action("DeleteWorkloadIdentityTemplate")
DeleteWorkloadIdentityTemplateAttestationPolicy = Action(
    "DeleteWorkloadIdentityTemplateAttestationPolicy"
)
DetachGroupPolicy = Action("DetachGroupPolicy")
DetachRolePolicy = Action("DetachRolePolicy")
DetachUserPolicy = Action("DetachUserPolicy")
DisableOrganizationLevelResources = Action("DisableOrganizationLevelResources")
DisableOrganizationsRootCredentialsManagement = Action(
    "DisableOrganizationsRootCredentialsManagement"
)
DisableOrganizationsRootSessions = Action("DisableOrganizationsRootSessions")
DisableOutboundWebIdentityFederation = Action("DisableOutboundWebIdentityFederation")
DisableWorkloadIdentityProviderOutboundSigner = Action(
    "DisableWorkloadIdentityProviderOutboundSigner"
)
DisassociateWorkloadIdentityTemplate = Action("DisassociateWorkloadIdentityTemplate")
EnableMFADevice = Action("EnableMFADevice")
EnableOrganizationLevelResources = Action("EnableOrganizationLevelResources")
EnableOrganizationsRootCredentialsManagement = Action(
    "EnableOrganizationsRootCredentialsManagement"
)
EnableOrganizationsRootSessions = Action("EnableOrganizationsRootSessions")
EnableOutboundWebIdentityFederation = Action("EnableOutboundWebIdentityFederation")
EnableWorkloadIdentityProviderOutboundSigner = Action(
    "EnableWorkloadIdentityProviderOutboundSigner"
)
FinalizeSmsMfaRegistration = Action("FinalizeSmsMfaRegistration")
GenerateCredentialReport = Action("GenerateCredentialReport")
GenerateOrganizationsAccessReport = Action("GenerateOrganizationsAccessReport")
GenerateServiceLastAccessedDetails = Action("GenerateServiceLastAccessedDetails")
GetAccessKeyLastUsed = Action("GetAccessKeyLastUsed")
GetAccountAuthorizationDetails = Action("GetAccountAuthorizationDetails")
GetAccountEmailAddress = Action("GetAccountEmailAddress")
GetAccountName = Action("GetAccountName")
GetAccountPasswordPolicy = Action("GetAccountPasswordPolicy")
GetAccountProperties = Action("GetAccountProperties")
GetAccountSummary = Action("GetAccountSummary")
GetCloudFrontPublicKey = Action("GetCloudFrontPublicKey")
GetContextKeysForCustomPolicy = Action("GetContextKeysForCustomPolicy")
GetContextKeysForPrincipalPolicy = Action("GetContextKeysForPrincipalPolicy")
GetCredentialReport = Action("GetCredentialReport")
GetDelegationRequest = Action("GetDelegationRequest")
GetGroup = Action("GetGroup")
GetGroupPolicy = Action("GetGroupPolicy")
GetHumanReadableSummary = Action("GetHumanReadableSummary")
GetInstanceProfile = Action("GetInstanceProfile")
GetLoginProfile = Action("GetLoginProfile")
GetMFADevice = Action("GetMFADevice")
GetOpenIDConnectProvider = Action("GetOpenIDConnectProvider")
GetOrganizationsAccessReport = Action("GetOrganizationsAccessReport")
GetOutboundWebIdentityFederationInfo = Action("GetOutboundWebIdentityFederationInfo")
GetPolicy = Action("GetPolicy")
GetPolicyVersion = Action("GetPolicyVersion")
GetRequestAuthorizationDetails = Action("GetRequestAuthorizationDetails")
GetRequestAuthorizationPolicy = Action("GetRequestAuthorizationPolicy")
GetRole = Action("GetRole")
GetRolePolicy = Action("GetRolePolicy")
GetRoleTemplateVersion = Action("GetRoleTemplateVersion")
GetSAMLProvider = Action("GetSAMLProvider")
GetSSHPublicKey = Action("GetSSHPublicKey")
GetServerCertificate = Action("GetServerCertificate")
GetServiceLastAccessedDetails = Action("GetServiceLastAccessedDetails")
GetServiceLastAccessedDetailsWithEntities = Action(
    "GetServiceLastAccessedDetailsWithEntities"
)
GetServiceLinkedRoleDeletionStatus = Action("GetServiceLinkedRoleDeletionStatus")
GetUser = Action("GetUser")
GetUserPolicy = Action("GetUserPolicy")
GetWorkloadIdentityProvider = Action("GetWorkloadIdentityProvider")
GetWorkloadIdentityProviderDeletionStatus = Action(
    "GetWorkloadIdentityProviderDeletionStatus"
)
GetWorkloadIdentityProviderResourcePolicy = Action(
    "GetWorkloadIdentityProviderResourcePolicy"
)
GetWorkloadIdentityTemplate = Action("GetWorkloadIdentityTemplate")
GetWorkloadIdentityTemplateAttestationPolicy = Action(
    "GetWorkloadIdentityTemplateAttestationPolicy"
)
ListAccessKeys = Action("ListAccessKeys")
ListAccountAliases = Action("ListAccountAliases")
ListAttachedGroupPolicies = Action("ListAttachedGroupPolicies")
ListAttachedRolePolicies = Action("ListAttachedRolePolicies")
ListAttachedUserPolicies = Action("ListAttachedUserPolicies")
ListCloudFrontPublicKeys = Action("ListCloudFrontPublicKeys")
ListDelegationRequests = Action("ListDelegationRequests")
ListEntitiesForPolicy = Action("ListEntitiesForPolicy")
ListGroupPolicies = Action("ListGroupPolicies")
ListGroups = Action("ListGroups")
ListGroupsForUser = Action("ListGroupsForUser")
ListInstanceProfileTags = Action("ListInstanceProfileTags")
ListInstanceProfiles = Action("ListInstanceProfiles")
ListInstanceProfilesForRole = Action("ListInstanceProfilesForRole")
ListMFADeviceTags = Action("ListMFADeviceTags")
ListMFADevices = Action("ListMFADevices")
ListOpenIDConnectProviderTags = Action("ListOpenIDConnectProviderTags")
ListOpenIDConnectProviders = Action("ListOpenIDConnectProviders")
ListOrganizationsFeatures = Action("ListOrganizationsFeatures")
ListPolicies = Action("ListPolicies")
ListPoliciesGrantingServiceAccess = Action("ListPoliciesGrantingServiceAccess")
ListPolicyTags = Action("ListPolicyTags")
ListPolicyVersions = Action("ListPolicyVersions")
ListRolePolicies = Action("ListRolePolicies")
ListRoleTags = Action("ListRoleTags")
ListRoles = Action("ListRoles")
ListSAMLProviderTags = Action("ListSAMLProviderTags")
ListSAMLProviders = Action("ListSAMLProviders")
ListSSHPublicKeys = Action("ListSSHPublicKeys")
ListSTSRegionalEndpointsStatus = Action("ListSTSRegionalEndpointsStatus")
ListServerCertificateTags = Action("ListServerCertificateTags")
ListServerCertificates = Action("ListServerCertificates")
ListServiceSpecificCredentials = Action("ListServiceSpecificCredentials")
ListSigningCertificates = Action("ListSigningCertificates")
ListUserPolicies = Action("ListUserPolicies")
ListUserTags = Action("ListUserTags")
ListUsers = Action("ListUsers")
ListVirtualMFADevices = Action("ListVirtualMFADevices")
ListWorkloadIdentityProviderOutboundSigners = Action(
    "ListWorkloadIdentityProviderOutboundSigners"
)
ListWorkloadIdentityProviderTags = Action("ListWorkloadIdentityProviderTags")
ListWorkloadIdentityProviders = Action("ListWorkloadIdentityProviders")
ListWorkloadIdentityTemplateTags = Action("ListWorkloadIdentityTemplateTags")
ListWorkloadIdentityTemplates = Action("ListWorkloadIdentityTemplates")
PassRole = Action("PassRole")
PassWorkloadIdentityTemplate = Action("PassWorkloadIdentityTemplate")
PutAccountProperties = Action("PutAccountProperties")
PutGroupPolicy = Action("PutGroupPolicy")
PutRolePermissionsBoundary = Action("PutRolePermissionsBoundary")
PutRolePolicy = Action("PutRolePolicy")
PutUserPermissionsBoundary = Action("PutUserPermissionsBoundary")
PutUserPolicy = Action("PutUserPolicy")
PutWorkloadIdentityProviderResourcePolicy = Action(
    "PutWorkloadIdentityProviderResourcePolicy"
)
PutWorkloadIdentityTemplateAttestationPolicy = Action(
    "PutWorkloadIdentityTemplateAttestationPolicy"
)
RejectDelegationRequest = Action("RejectDelegationRequest")
RemoveClientIDFromOpenIDConnectProvider = Action(
    "RemoveClientIDFromOpenIDConnectProvider"
)
RemoveRoleFromInstanceProfile = Action("RemoveRoleFromInstanceProfile")
RemoveUserFromGroup = Action("RemoveUserFromGroup")
RequestSmsMfaRegistration = Action("RequestSmsMfaRegistration")
ResetServiceSpecificCredential = Action("ResetServiceSpecificCredential")
ResyncMFADevice = Action("ResyncMFADevice")
SendDelegationToken = Action("SendDelegationToken")
SetDefaultPolicyVersion = Action("SetDefaultPolicyVersion")
SetSTSRegionalEndpointStatus = Action("SetSTSRegionalEndpointStatus")
SetSecurityTokenServicePreferences = Action("SetSecurityTokenServicePreferences")
SimulateCustomPolicy = Action("SimulateCustomPolicy")
SimulatePrincipalPolicy = Action("SimulatePrincipalPolicy")
TagInstanceProfile = Action("TagInstanceProfile")
TagMFADevice = Action("TagMFADevice")
TagOpenIDConnectProvider = Action("TagOpenIDConnectProvider")
TagPolicy = Action("TagPolicy")
TagRole = Action("TagRole")
TagSAMLProvider = Action("TagSAMLProvider")
TagServerCertificate = Action("TagServerCertificate")
TagUser = Action("TagUser")
TagWorkloadIdentityProvider = Action("TagWorkloadIdentityProvider")
TagWorkloadIdentityTemplate = Action("TagWorkloadIdentityTemplate")
TestRequestAuthorizationPolicies = Action("TestRequestAuthorizationPolicies")
UntagInstanceProfile = Action("UntagInstanceProfile")
UntagMFADevice = Action("UntagMFADevice")
UntagOpenIDConnectProvider = Action("UntagOpenIDConnectProvider")
UntagPolicy = Action("UntagPolicy")
UntagRole = Action("UntagRole")
UntagSAMLProvider = Action("UntagSAMLProvider")
UntagServerCertificate = Action("UntagServerCertificate")
UntagUser = Action("UntagUser")
UntagWorkloadIdentityProvider = Action("UntagWorkloadIdentityProvider")
UntagWorkloadIdentityTemplate = Action("UntagWorkloadIdentityTemplate")
UpdateAccessKey = Action("UpdateAccessKey")
UpdateAccountEmailAddress = Action("UpdateAccountEmailAddress")
UpdateAccountName = Action("UpdateAccountName")
UpdateAccountPasswordPolicy = Action("UpdateAccountPasswordPolicy")
UpdateAssumeRolePolicy = Action("UpdateAssumeRolePolicy")
UpdateCloudFrontPublicKey = Action("UpdateCloudFrontPublicKey")
UpdateDelegationRequest = Action("UpdateDelegationRequest")
UpdateGroup = Action("UpdateGroup")
UpdateLoginProfile = Action("UpdateLoginProfile")
UpdateOpenIDConnectProvider = Action("UpdateOpenIDConnectProvider")
UpdateOpenIDConnectProviderThumbprint = Action("UpdateOpenIDConnectProviderThumbprint")
UpdateRole = Action("UpdateRole")
UpdateRoleDescription = Action("UpdateRoleDescription")
UpdateSAMLProvider = Action("UpdateSAMLProvider")
UpdateSSHPublicKey = Action("UpdateSSHPublicKey")
UpdateServerCertificate = Action("UpdateServerCertificate")
UpdateServiceSpecificCredential = Action("UpdateServiceSpecificCredential")
UpdateSigningCertificate = Action("UpdateSigningCertificate")
UpdateUser = Action("UpdateUser")
UpdateWorkloadIdentityProviderOutboundSigner = Action(
    "UpdateWorkloadIdentityProviderOutboundSigner"
)
UploadCloudFrontPublicKey = Action("UploadCloudFrontPublicKey")
UploadSSHPublicKey = Action("UploadSSHPublicKey")
UploadServerCertificate = Action("UploadServerCertificate")
UploadSigningCertificate = Action("UploadSigningCertificate")
