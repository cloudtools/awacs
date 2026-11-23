# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Route 53"
prefix = "route53"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


ActivateKeySigningKey = Action("ActivateKeySigningKey")
AssociateVPCWithHostedZone = Action("AssociateVPCWithHostedZone")
ChangeCidrCollection = Action("ChangeCidrCollection")
ChangeResourceRecordSets = Action("ChangeResourceRecordSets")
ChangeTagsForResource = Action("ChangeTagsForResource")
CreateCidrCollection = Action("CreateCidrCollection")
CreateHealthCheck = Action("CreateHealthCheck")
CreateHealthCheckSource = Action("CreateHealthCheckSource")
CreateHostedZone = Action("CreateHostedZone")
CreateIpGuardrailPolicy = Action("CreateIpGuardrailPolicy")
CreateKeySigningKey = Action("CreateKeySigningKey")
CreateQueryLoggingConfig = Action("CreateQueryLoggingConfig")
CreateResourceRecordSetProtections = Action("CreateResourceRecordSetProtections")
CreateReusableDelegationSet = Action("CreateReusableDelegationSet")
CreateTrafficPolicy = Action("CreateTrafficPolicy")
CreateTrafficPolicyInstance = Action("CreateTrafficPolicyInstance")
CreateTrafficPolicyVersion = Action("CreateTrafficPolicyVersion")
CreateVPCAssociationAuthorization = Action("CreateVPCAssociationAuthorization")
DeactivateKeySigningKey = Action("DeactivateKeySigningKey")
DeleteCidrCollection = Action("DeleteCidrCollection")
DeleteHealthCheck = Action("DeleteHealthCheck")
DeleteHealthCheckSource = Action("DeleteHealthCheckSource")
DeleteHostedZone = Action("DeleteHostedZone")
DeleteIpGuardrailPolicy = Action("DeleteIpGuardrailPolicy")
DeleteKeySigningKey = Action("DeleteKeySigningKey")
DeleteQueryLoggingConfig = Action("DeleteQueryLoggingConfig")
DeleteResourceRecordSetProtections = Action("DeleteResourceRecordSetProtections")
DeleteReusableDelegationSet = Action("DeleteReusableDelegationSet")
DeleteTrafficPolicy = Action("DeleteTrafficPolicy")
DeleteTrafficPolicyInstance = Action("DeleteTrafficPolicyInstance")
DeleteVPCAssociationAuthorization = Action("DeleteVPCAssociationAuthorization")
DisableDomainAutoRenew = Action("DisableDomainAutoRenew")
DisableHostedZoneDNSSEC = Action("DisableHostedZoneDNSSEC")
DisassociateVPCFromHostedZone = Action("DisassociateVPCFromHostedZone")
EnableDomainAutoRenew = Action("EnableDomainAutoRenew")
EnableHostedZoneDNSSEC = Action("EnableHostedZoneDNSSEC")
GetAccountLimit = Action("GetAccountLimit")
GetChange = Action("GetChange")
GetCheckerIpRanges = Action("GetCheckerIpRanges")
GetDNSSEC = Action("GetDNSSEC")
GetGeoLocation = Action("GetGeoLocation")
GetHealthCheck = Action("GetHealthCheck")
GetHealthCheckCount = Action("GetHealthCheckCount")
GetHealthCheckLastFailureReason = Action("GetHealthCheckLastFailureReason")
GetHealthCheckSource = Action("GetHealthCheckSource")
GetHealthCheckStatus = Action("GetHealthCheckStatus")
GetHostedZone = Action("GetHostedZone")
GetHostedZoneChangeBatch = Action("GetHostedZoneChangeBatch")
GetHostedZoneCount = Action("GetHostedZoneCount")
GetHostedZoneLimit = Action("GetHostedZoneLimit")
GetIpGuardrailPolicy = Action("GetIpGuardrailPolicy")
GetQueryLoggingConfig = Action("GetQueryLoggingConfig")
GetReusableDelegationSet = Action("GetReusableDelegationSet")
GetReusableDelegationSetLimit = Action("GetReusableDelegationSetLimit")
GetTrafficPolicy = Action("GetTrafficPolicy")
GetTrafficPolicyInstance = Action("GetTrafficPolicyInstance")
GetTrafficPolicyInstanceCount = Action("GetTrafficPolicyInstanceCount")
ListCidrBlocks = Action("ListCidrBlocks")
ListCidrCollections = Action("ListCidrCollections")
ListCidrLocations = Action("ListCidrLocations")
ListGeoLocations = Action("ListGeoLocations")
ListHealthCheckSources = Action("ListHealthCheckSources")
ListHealthChecks = Action("ListHealthChecks")
ListHealthChecksBySource = Action("ListHealthChecksBySource")
ListHostedZoneChangeBatches = Action("ListHostedZoneChangeBatches")
ListHostedZones = Action("ListHostedZones")
ListHostedZonesByName = Action("ListHostedZonesByName")
ListHostedZonesByVPC = Action("ListHostedZonesByVPC")
ListIpGuardrailPolicies = Action("ListIpGuardrailPolicies")
ListQueryLoggingConfigs = Action("ListQueryLoggingConfigs")
ListResourceRecordSetProtections = Action("ListResourceRecordSetProtections")
ListResourceRecordSets = Action("ListResourceRecordSets")
ListReusableDelegationSets = Action("ListReusableDelegationSets")
ListTagsForResource = Action("ListTagsForResource")
ListTagsForResources = Action("ListTagsForResources")
ListTrafficPolicies = Action("ListTrafficPolicies")
ListTrafficPolicyInstances = Action("ListTrafficPolicyInstances")
ListTrafficPolicyInstancesByHostedZone = Action(
    "ListTrafficPolicyInstancesByHostedZone"
)
ListTrafficPolicyInstancesByPolicy = Action("ListTrafficPolicyInstancesByPolicy")
ListTrafficPolicyVersions = Action("ListTrafficPolicyVersions")
ListVPCAssociationAuthorizations = Action("ListVPCAssociationAuthorizations")
TestDNSAnswer = Action("TestDNSAnswer")
UpdateHealthCheck = Action("UpdateHealthCheck")
UpdateHostedZoneComment = Action("UpdateHostedZoneComment")
UpdateHostedZoneFeatures = Action("UpdateHostedZoneFeatures")
UpdateHostedZoneTier = Action("UpdateHostedZoneTier")
UpdateIpGuardrailPolicy = Action("UpdateIpGuardrailPolicy")
UpdateTrafficPolicyComment = Action("UpdateTrafficPolicyComment")
UpdateTrafficPolicyInstance = Action("UpdateTrafficPolicyInstance")
