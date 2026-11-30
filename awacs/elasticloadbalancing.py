# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Elastic Load Balancing"
prefix = "elasticloadbalancing"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AddListenerCertificates = Action("AddListenerCertificates")
AddTags = Action("AddTags")
AddTrustStoreRevocations = Action("AddTrustStoreRevocations")
AllowVendedLogDeliveryForResource = Action("AllowVendedLogDeliveryForResource")
ApplySecurityGroupsToLoadBalancer = Action("ApplySecurityGroupsToLoadBalancer")
AssociateCertificate = Action("AssociateCertificate")
AttachLoadBalancerToSubnets = Action("AttachLoadBalancerToSubnets")
CancelProxyVersionUpdate = Action("CancelProxyVersionUpdate")
ConfigureHealthCheck = Action("ConfigureHealthCheck")
CreateAppCookieStickinessPolicy = Action("CreateAppCookieStickinessPolicy")
CreateLBCookieStickinessPolicy = Action("CreateLBCookieStickinessPolicy")
CreateListener = Action("CreateListener")
CreateLoadBalancer = Action("CreateLoadBalancer")
CreateLoadBalancerListeners = Action("CreateLoadBalancerListeners")
CreateLoadBalancerPolicy = Action("CreateLoadBalancerPolicy")
CreateProxy = Action("CreateProxy")
CreateProxyWafAssociation = Action("CreateProxyWafAssociation")
CreateRule = Action("CreateRule")
CreateTargetGroup = Action("CreateTargetGroup")
CreateTrustStore = Action("CreateTrustStore")
CreateWebACLAssociation = Action("CreateWebACLAssociation")
DeleteListener = Action("DeleteListener")
DeleteLoadBalancer = Action("DeleteLoadBalancer")
DeleteLoadBalancerListeners = Action("DeleteLoadBalancerListeners")
DeleteLoadBalancerPolicy = Action("DeleteLoadBalancerPolicy")
DeleteProxy = Action("DeleteProxy")
DeleteProxyWafAssociation = Action("DeleteProxyWafAssociation")
DeleteRule = Action("DeleteRule")
DeleteSharedTrustStoreAssociation = Action("DeleteSharedTrustStoreAssociation")
DeleteTargetGroup = Action("DeleteTargetGroup")
DeleteTrustStore = Action("DeleteTrustStore")
DeleteWebACLAssociation = Action("DeleteWebACLAssociation")
DeregisterInstancesFromLoadBalancer = Action("DeregisterInstancesFromLoadBalancer")
DeregisterTargets = Action("DeregisterTargets")
DescribeAccountLimits = Action("DescribeAccountLimits")
DescribeCapacityReservation = Action("DescribeCapacityReservation")
DescribeInstanceHealth = Action("DescribeInstanceHealth")
DescribeListenerAttributes = Action("DescribeListenerAttributes")
DescribeListenerCertificates = Action("DescribeListenerCertificates")
DescribeListeners = Action("DescribeListeners")
DescribeLoadBalancerAttributes = Action("DescribeLoadBalancerAttributes")
DescribeLoadBalancerPolicies = Action("DescribeLoadBalancerPolicies")
DescribeLoadBalancerPolicyTypes = Action("DescribeLoadBalancerPolicyTypes")
DescribeLoadBalancers = Action("DescribeLoadBalancers")
DescribeRules = Action("DescribeRules")
DescribeSSLPolicies = Action("DescribeSSLPolicies")
DescribeTags = Action("DescribeTags")
DescribeTargetGroupAttributes = Action("DescribeTargetGroupAttributes")
DescribeTargetGroups = Action("DescribeTargetGroups")
DescribeTargetHealth = Action("DescribeTargetHealth")
DescribeTrustStoreAssociations = Action("DescribeTrustStoreAssociations")
DescribeTrustStoreRevocations = Action("DescribeTrustStoreRevocations")
DescribeTrustStores = Action("DescribeTrustStores")
DescribeWebACLAssociation = Action("DescribeWebACLAssociation")
DetachLoadBalancerFromSubnets = Action("DetachLoadBalancerFromSubnets")
DisableAvailabilityZonesForLoadBalancer = Action(
    "DisableAvailabilityZonesForLoadBalancer"
)
DisassociateCertificate = Action("DisassociateCertificate")
EnableAvailabilityZonesForLoadBalancer = Action(
    "EnableAvailabilityZonesForLoadBalancer"
)
GetLoadBalancerWebACL = Action("GetLoadBalancerWebACL")
GetProxy = Action("GetProxy")
GetProxyAttributes = Action("GetProxyAttributes")
GetProxyConfigurationContents = Action("GetProxyConfigurationContents")
GetProxyUpdate = Action("GetProxyUpdate")
GetProxyWafAssociation = Action("GetProxyWafAssociation")
GetResourcePolicy = Action("GetResourcePolicy")
GetTrustStoreCaCertificatesBundle = Action("GetTrustStoreCaCertificatesBundle")
GetTrustStoreRevocationContent = Action("GetTrustStoreRevocationContent")
ListCertificateAssociations = Action("ListCertificateAssociations")
ListProxies = Action("ListProxies")
ListProxyUpdates = Action("ListProxyUpdates")
ListProxyVersions = Action("ListProxyVersions")
ListProxyWafAssociations = Action("ListProxyWafAssociations")
ListTagsForResource = Action("ListTagsForResource")
ModifyCapacityReservation = Action("ModifyCapacityReservation")
ModifyIpPools = Action("ModifyIpPools")
ModifyListener = Action("ModifyListener")
ModifyListenerAttributes = Action("ModifyListenerAttributes")
ModifyLoadBalancerAttributes = Action("ModifyLoadBalancerAttributes")
ModifyRule = Action("ModifyRule")
ModifyTargetGroup = Action("ModifyTargetGroup")
ModifyTargetGroupAttributes = Action("ModifyTargetGroupAttributes")
ModifyTrustStore = Action("ModifyTrustStore")
RegisterInstancesWithLoadBalancer = Action("RegisterInstancesWithLoadBalancer")
RegisterTargets = Action("RegisterTargets")
RemoveListenerCertificates = Action("RemoveListenerCertificates")
RemoveTags = Action("RemoveTags")
RemoveTrustStoreRevocations = Action("RemoveTrustStoreRevocations")
SetIpAddressType = Action("SetIpAddressType")
SetLoadBalancerListenerSSLCertificate = Action("SetLoadBalancerListenerSSLCertificate")
SetLoadBalancerPoliciesForBackendServer = Action(
    "SetLoadBalancerPoliciesForBackendServer"
)
SetLoadBalancerPoliciesOfListener = Action("SetLoadBalancerPoliciesOfListener")
SetRulePriorities = Action("SetRulePriorities")
SetSecurityGroups = Action("SetSecurityGroups")
SetSubnets = Action("SetSubnets")
SetWebAcl = Action("SetWebAcl")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateProxyAttributes = Action("UpdateProxyAttributes")
UpdateProxyConfiguration = Action("UpdateProxyConfiguration")
UpdateProxyNetworkConfiguration = Action("UpdateProxyNetworkConfiguration")
UpdateProxyVersion = Action("UpdateProxyVersion")
