# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon EC2"
prefix = "ec2"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcceptAddressTransfer = Action("AcceptAddressTransfer")
AcceptCapacityReservationBillingOwnership = Action(
    "AcceptCapacityReservationBillingOwnership"
)
AcceptReservedInstancesExchangeQuote = Action("AcceptReservedInstancesExchangeQuote")
AcceptTransitGatewayClientVpnAttachment = Action(
    "AcceptTransitGatewayClientVpnAttachment"
)
AcceptTransitGatewayMulticastDomainAssociations = Action(
    "AcceptTransitGatewayMulticastDomainAssociations"
)
AcceptTransitGatewayPeeringAttachment = Action("AcceptTransitGatewayPeeringAttachment")
AcceptTransitGatewaySseConnectAttachment = Action(
    "AcceptTransitGatewaySseConnectAttachment"
)
AcceptTransitGatewayVpcAttachment = Action("AcceptTransitGatewayVpcAttachment")
AcceptVpcEndpointConnections = Action("AcceptVpcEndpointConnections")
AcceptVpcPeeringConnection = Action("AcceptVpcPeeringConnection")
AdvertiseByoipCidr = Action("AdvertiseByoipCidr")
AllocateAddress = Action("AllocateAddress")
AllocateHosts = Action("AllocateHosts")
AllocateIpamPoolCidr = Action("AllocateIpamPoolCidr")
ApplySecurityGroupsToClientVpnTargetNetwork = Action(
    "ApplySecurityGroupsToClientVpnTargetNetwork"
)
AssignIpv6Addresses = Action("AssignIpv6Addresses")
AssignPrivateIpAddresses = Action("AssignPrivateIpAddresses")
AssignPrivateNatGatewayAddress = Action("AssignPrivateNatGatewayAddress")
AssociateAddress = Action("AssociateAddress")
AssociateApplicationStatusCheck = Action("AssociateApplicationStatusCheck")
AssociateCapacityReservationBillingOwner = Action(
    "AssociateCapacityReservationBillingOwner"
)
AssociateClientVpnTargetNetwork = Action("AssociateClientVpnTargetNetwork")
AssociateDhcpOptions = Action("AssociateDhcpOptions")
AssociateEnclaveCertificateIamRole = Action("AssociateEnclaveCertificateIamRole")
AssociateIamInstanceProfile = Action("AssociateIamInstanceProfile")
AssociateInstanceEventWindow = Action("AssociateInstanceEventWindow")
AssociateIpamByoasn = Action("AssociateIpamByoasn")
AssociateIpamResourceDiscovery = Action("AssociateIpamResourceDiscovery")
AssociateNatGatewayAddress = Action("AssociateNatGatewayAddress")
AssociateRouteServer = Action("AssociateRouteServer")
AssociateRouteTable = Action("AssociateRouteTable")
AssociateSecurityGroupVpc = Action("AssociateSecurityGroupVpc")
AssociateSubnetCidrBlock = Action("AssociateSubnetCidrBlock")
AssociateTransitGatewayMulticastDomain = Action(
    "AssociateTransitGatewayMulticastDomain"
)
AssociateTransitGatewayPolicyTable = Action("AssociateTransitGatewayPolicyTable")
AssociateTransitGatewayRouteTable = Action("AssociateTransitGatewayRouteTable")
AssociateTrunkInterface = Action("AssociateTrunkInterface")
AssociateVerifiedAccessInstanceWebAcl = Action("AssociateVerifiedAccessInstanceWebAcl")
AssociateVpcCidrBlock = Action("AssociateVpcCidrBlock")
AttachApplianceToNatGateway = Action("AttachApplianceToNatGateway")
AttachClassicLinkVpc = Action("AttachClassicLinkVpc")
AttachImageWatermark = Action("AttachImageWatermark")
AttachInternetGateway = Action("AttachInternetGateway")
AttachNetworkInterface = Action("AttachNetworkInterface")
AttachResourcesToPlacementGroup = Action("AttachResourcesToPlacementGroup")
AttachVerifiedAccessTrustProvider = Action("AttachVerifiedAccessTrustProvider")
AttachVolume = Action("AttachVolume")
AttachVpnGateway = Action("AttachVpnGateway")
AuthorizeClientVpnIngress = Action("AuthorizeClientVpnIngress")
AuthorizeSecurityGroupEgress = Action("AuthorizeSecurityGroupEgress")
AuthorizeSecurityGroupIngress = Action("AuthorizeSecurityGroupIngress")
BatchModifyIpamRoutingPolicyRegistrations = Action(
    "BatchModifyIpamRoutingPolicyRegistrations"
)
BundleInstance = Action("BundleInstance")
CancelBundleTask = Action("CancelBundleTask")
CancelCapacityReservation = Action("CancelCapacityReservation")
CancelCapacityReservationFleets = Action("CancelCapacityReservationFleets")
CancelConversionTask = Action("CancelConversionTask")
CancelDeclarativePoliciesReport = Action("CancelDeclarativePoliciesReport")
CancelExportTask = Action("CancelExportTask")
CancelImageLaunchPermission = Action("CancelImageLaunchPermission")
CancelImportTask = Action("CancelImportTask")
CancelReservedInstancesListing = Action("CancelReservedInstancesListing")
CancelSpotFleetRequests = Action("CancelSpotFleetRequests")
CancelSpotInstanceRequests = Action("CancelSpotInstanceRequests")
ConfirmProductInstance = Action("ConfirmProductInstance")
CopyFpgaImage = Action("CopyFpgaImage")
CopyImage = Action("CopyImage")
CopySnapshot = Action("CopySnapshot")
CopyVolumes = Action("CopyVolumes")
CreateApplicationStatusCheck = Action("CreateApplicationStatusCheck")
CreateCapacityManagerDataExport = Action("CreateCapacityManagerDataExport")
CreateCapacityReservation = Action("CreateCapacityReservation")
CreateCapacityReservationBySplitting = Action("CreateCapacityReservationBySplitting")
CreateCapacityReservationCancellationQuote = Action(
    "CreateCapacityReservationCancellationQuote"
)
CreateCapacityReservationDateChangeQuote = Action(
    "CreateCapacityReservationDateChangeQuote"
)
CreateCapacityReservationFleet = Action("CreateCapacityReservationFleet")
CreateCarrierGateway = Action("CreateCarrierGateway")
CreateClientVpnEndpoint = Action("CreateClientVpnEndpoint")
CreateClientVpnRoute = Action("CreateClientVpnRoute")
CreateCoipCidr = Action("CreateCoipCidr")
CreateCoipPool = Action("CreateCoipPool")
CreateCoipPoolPermission = Action("CreateCoipPoolPermission")
CreateCustomerGateway = Action("CreateCustomerGateway")
CreateDefaultSubnet = Action("CreateDefaultSubnet")
CreateDefaultVpc = Action("CreateDefaultVpc")
CreateDelegateMacVolumeOwnershipTask = Action("CreateDelegateMacVolumeOwnershipTask")
CreateDhcpOptions = Action("CreateDhcpOptions")
CreateEgressOnlyInternetGateway = Action("CreateEgressOnlyInternetGateway")
CreateFleet = Action("CreateFleet")
CreateFlowLogs = Action("CreateFlowLogs")
CreateFpgaImage = Action("CreateFpgaImage")
CreateImage = Action("CreateImage")
CreateImageUsageReport = Action("CreateImageUsageReport")
CreateInstanceConnectEndpoint = Action("CreateInstanceConnectEndpoint")
CreateInstanceEventWindow = Action("CreateInstanceEventWindow")
CreateInstanceExportTask = Action("CreateInstanceExportTask")
CreateInternetGateway = Action("CreateInternetGateway")
CreateInterruptibleCapacityReservationAllocation = Action(
    "CreateInterruptibleCapacityReservationAllocation"
)
CreateIpam = Action("CreateIpam")
CreateIpamExternalResourceVerificationToken = Action(
    "CreateIpamExternalResourceVerificationToken"
)
CreateIpamInternetRegistryAssociation = Action("CreateIpamInternetRegistryAssociation")
CreateIpamPolicy = Action("CreateIpamPolicy")
CreateIpamPool = Action("CreateIpamPool")
CreateIpamPrefixListResolver = Action("CreateIpamPrefixListResolver")
CreateIpamPrefixListResolverTarget = Action("CreateIpamPrefixListResolverTarget")
CreateIpamResourceDiscovery = Action("CreateIpamResourceDiscovery")
CreateIpamRoutingPolicyRegistration = Action("CreateIpamRoutingPolicyRegistration")
CreateIpamScope = Action("CreateIpamScope")
CreateKeyPair = Action("CreateKeyPair")
CreateLaunchTemplate = Action("CreateLaunchTemplate")
CreateLaunchTemplateVersion = Action("CreateLaunchTemplateVersion")
CreateLocalGatewayRoute = Action("CreateLocalGatewayRoute")
CreateLocalGatewayRouteTable = Action("CreateLocalGatewayRouteTable")
CreateLocalGatewayRouteTablePermission = Action(
    "CreateLocalGatewayRouteTablePermission"
)
CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation = Action(
    "CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation"
)
CreateLocalGatewayRouteTableVpcAssociation = Action(
    "CreateLocalGatewayRouteTableVpcAssociation"
)
CreateLocalGatewayVirtualInterface = Action("CreateLocalGatewayVirtualInterface")
CreateLocalGatewayVirtualInterfaceGroup = Action(
    "CreateLocalGatewayVirtualInterfaceGroup"
)
CreateMacSystemIntegrityProtectionModificationTask = Action(
    "CreateMacSystemIntegrityProtectionModificationTask"
)
CreateManagedPrefixList = Action("CreateManagedPrefixList")
CreateNatGateway = Action("CreateNatGateway")
CreateNetworkAcl = Action("CreateNetworkAcl")
CreateNetworkAclEntry = Action("CreateNetworkAclEntry")
CreateNetworkInsightsAccessScope = Action("CreateNetworkInsightsAccessScope")
CreateNetworkInsightsPath = Action("CreateNetworkInsightsPath")
CreateNetworkInterface = Action("CreateNetworkInterface")
CreateNetworkInterfacePermission = Action("CreateNetworkInterfacePermission")
CreateOdbNetworkPeering = Action("CreateOdbNetworkPeering")
CreatePlacementGroup = Action("CreatePlacementGroup")
CreatePublicIpv4Pool = Action("CreatePublicIpv4Pool")
CreateReplaceRootVolumeTask = Action("CreateReplaceRootVolumeTask")
CreateReservedInstancesListing = Action("CreateReservedInstancesListing")
CreateRestoreImageTask = Action("CreateRestoreImageTask")
CreateRoute = Action("CreateRoute")
CreateRouteServer = Action("CreateRouteServer")
CreateRouteServerEndpoint = Action("CreateRouteServerEndpoint")
CreateRouteServerPeer = Action("CreateRouteServerPeer")
CreateRouteTable = Action("CreateRouteTable")
CreateSecondaryNetwork = Action("CreateSecondaryNetwork")
CreateSecondarySubnet = Action("CreateSecondarySubnet")
CreateSecurityGroup = Action("CreateSecurityGroup")
CreateSnapshot = Action("CreateSnapshot")
CreateSnapshots = Action("CreateSnapshots")
CreateSpotDatafeedSubscription = Action("CreateSpotDatafeedSubscription")
CreateStoreImageTask = Action("CreateStoreImageTask")
CreateSubnet = Action("CreateSubnet")
CreateSubnetCidrReservation = Action("CreateSubnetCidrReservation")
CreateTags = Action("CreateTags")
CreateTrafficMirrorFilter = Action("CreateTrafficMirrorFilter")
CreateTrafficMirrorFilterRule = Action("CreateTrafficMirrorFilterRule")
CreateTrafficMirrorSession = Action("CreateTrafficMirrorSession")
CreateTrafficMirrorTarget = Action("CreateTrafficMirrorTarget")
CreateTransitGateway = Action("CreateTransitGateway")
CreateTransitGatewayConnect = Action("CreateTransitGatewayConnect")
CreateTransitGatewayConnectPeer = Action("CreateTransitGatewayConnectPeer")
CreateTransitGatewayMeteringPolicy = Action("CreateTransitGatewayMeteringPolicy")
CreateTransitGatewayMeteringPolicyEntry = Action(
    "CreateTransitGatewayMeteringPolicyEntry"
)
CreateTransitGatewayMulticastDomain = Action("CreateTransitGatewayMulticastDomain")
CreateTransitGatewayNetworkFunctionAttachment = Action(
    "CreateTransitGatewayNetworkFunctionAttachment"
)
CreateTransitGatewayPeeringAttachment = Action("CreateTransitGatewayPeeringAttachment")
CreateTransitGatewayPolicyTable = Action("CreateTransitGatewayPolicyTable")
CreateTransitGatewayPolicyTableEntry = Action("CreateTransitGatewayPolicyTableEntry")
CreateTransitGatewayPrefixListReference = Action(
    "CreateTransitGatewayPrefixListReference"
)
CreateTransitGatewayRoute = Action("CreateTransitGatewayRoute")
CreateTransitGatewayRouteTable = Action("CreateTransitGatewayRouteTable")
CreateTransitGatewayRouteTableAnnouncement = Action(
    "CreateTransitGatewayRouteTableAnnouncement"
)
CreateTransitGatewayVpcAttachment = Action("CreateTransitGatewayVpcAttachment")
CreateVerifiedAccessEndpoint = Action("CreateVerifiedAccessEndpoint")
CreateVerifiedAccessGroup = Action("CreateVerifiedAccessGroup")
CreateVerifiedAccessInstance = Action("CreateVerifiedAccessInstance")
CreateVerifiedAccessTrustProvider = Action("CreateVerifiedAccessTrustProvider")
CreateVolume = Action("CreateVolume")
CreateVpc = Action("CreateVpc")
CreateVpcBlockPublicAccessExclusion = Action("CreateVpcBlockPublicAccessExclusion")
CreateVpcEncryptionControl = Action("CreateVpcEncryptionControl")
CreateVpcEndpoint = Action("CreateVpcEndpoint")
CreateVpcEndpointConnectionNotification = Action(
    "CreateVpcEndpointConnectionNotification"
)
CreateVpcEndpointServiceConfiguration = Action("CreateVpcEndpointServiceConfiguration")
CreateVpcPeeringConnection = Action("CreateVpcPeeringConnection")
CreateVpnConcentrator = Action("CreateVpnConcentrator")
CreateVpnConnection = Action("CreateVpnConnection")
CreateVpnConnectionRoute = Action("CreateVpnConnectionRoute")
CreateVpnGateway = Action("CreateVpnGateway")
DeleteApplicationStatusCheck = Action("DeleteApplicationStatusCheck")
DeleteCapacityManagerDataExport = Action("DeleteCapacityManagerDataExport")
DeleteCarrierGateway = Action("DeleteCarrierGateway")
DeleteClientVpnEndpoint = Action("DeleteClientVpnEndpoint")
DeleteClientVpnEndpointAuthorizationPolicy = Action(
    "DeleteClientVpnEndpointAuthorizationPolicy"
)
DeleteClientVpnRoute = Action("DeleteClientVpnRoute")
DeleteCoipCidr = Action("DeleteCoipCidr")
DeleteCoipPool = Action("DeleteCoipPool")
DeleteCoipPoolPermission = Action("DeleteCoipPoolPermission")
DeleteCustomerGateway = Action("DeleteCustomerGateway")
DeleteDhcpOptions = Action("DeleteDhcpOptions")
DeleteEgressOnlyInternetGateway = Action("DeleteEgressOnlyInternetGateway")
DeleteFleets = Action("DeleteFleets")
DeleteFlowLogs = Action("DeleteFlowLogs")
DeleteFpgaImage = Action("DeleteFpgaImage")
DeleteImageUsageReport = Action("DeleteImageUsageReport")
DeleteInstanceConnectEndpoint = Action("DeleteInstanceConnectEndpoint")
DeleteInstanceEventWindow = Action("DeleteInstanceEventWindow")
DeleteInternetGateway = Action("DeleteInternetGateway")
DeleteIpam = Action("DeleteIpam")
DeleteIpamExternalResourceVerificationToken = Action(
    "DeleteIpamExternalResourceVerificationToken"
)
DeleteIpamInternetRegistryAssociation = Action("DeleteIpamInternetRegistryAssociation")
DeleteIpamPolicy = Action("DeleteIpamPolicy")
DeleteIpamPool = Action("DeleteIpamPool")
DeleteIpamPrefixListResolver = Action("DeleteIpamPrefixListResolver")
DeleteIpamPrefixListResolverTarget = Action("DeleteIpamPrefixListResolverTarget")
DeleteIpamResourceDiscovery = Action("DeleteIpamResourceDiscovery")
DeleteIpamRoutingPolicyRegistration = Action("DeleteIpamRoutingPolicyRegistration")
DeleteIpamScope = Action("DeleteIpamScope")
DeleteKeyPair = Action("DeleteKeyPair")
DeleteLaunchTemplate = Action("DeleteLaunchTemplate")
DeleteLaunchTemplateVersions = Action("DeleteLaunchTemplateVersions")
DeleteLocalGatewayRoute = Action("DeleteLocalGatewayRoute")
DeleteLocalGatewayRouteTable = Action("DeleteLocalGatewayRouteTable")
DeleteLocalGatewayRouteTablePermission = Action(
    "DeleteLocalGatewayRouteTablePermission"
)
DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation = Action(
    "DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation"
)
DeleteLocalGatewayRouteTableVpcAssociation = Action(
    "DeleteLocalGatewayRouteTableVpcAssociation"
)
DeleteLocalGatewayVirtualInterface = Action("DeleteLocalGatewayVirtualInterface")
DeleteLocalGatewayVirtualInterfaceGroup = Action(
    "DeleteLocalGatewayVirtualInterfaceGroup"
)
DeleteManagedPrefixList = Action("DeleteManagedPrefixList")
DeleteNatGateway = Action("DeleteNatGateway")
DeleteNetworkAcl = Action("DeleteNetworkAcl")
DeleteNetworkAclEntry = Action("DeleteNetworkAclEntry")
DeleteNetworkInsightsAccessScope = Action("DeleteNetworkInsightsAccessScope")
DeleteNetworkInsightsAccessScopeAnalysis = Action(
    "DeleteNetworkInsightsAccessScopeAnalysis"
)
DeleteNetworkInsightsAnalysis = Action("DeleteNetworkInsightsAnalysis")
DeleteNetworkInsightsPath = Action("DeleteNetworkInsightsPath")
DeleteNetworkInterface = Action("DeleteNetworkInterface")
DeleteNetworkInterfacePermission = Action("DeleteNetworkInterfacePermission")
DeleteOdbNetworkPeering = Action("DeleteOdbNetworkPeering")
DeletePlacementGroup = Action("DeletePlacementGroup")
DeletePublicIpv4Pool = Action("DeletePublicIpv4Pool")
DeleteQueuedReservedInstances = Action("DeleteQueuedReservedInstances")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DeleteRoute = Action("DeleteRoute")
DeleteRouteServer = Action("DeleteRouteServer")
DeleteRouteServerEndpoint = Action("DeleteRouteServerEndpoint")
DeleteRouteServerPeer = Action("DeleteRouteServerPeer")
DeleteRouteTable = Action("DeleteRouteTable")
DeleteSecondaryNetwork = Action("DeleteSecondaryNetwork")
DeleteSecondarySubnet = Action("DeleteSecondarySubnet")
DeleteSecurityGroup = Action("DeleteSecurityGroup")
DeleteSnapshot = Action("DeleteSnapshot")
DeleteSpotDatafeedSubscription = Action("DeleteSpotDatafeedSubscription")
DeleteSubnet = Action("DeleteSubnet")
DeleteSubnetCidrReservation = Action("DeleteSubnetCidrReservation")
DeleteTags = Action("DeleteTags")
DeleteTrafficMirrorFilter = Action("DeleteTrafficMirrorFilter")
DeleteTrafficMirrorFilterRule = Action("DeleteTrafficMirrorFilterRule")
DeleteTrafficMirrorSession = Action("DeleteTrafficMirrorSession")
DeleteTrafficMirrorTarget = Action("DeleteTrafficMirrorTarget")
DeleteTransitGateway = Action("DeleteTransitGateway")
DeleteTransitGatewayClientVpnAttachment = Action(
    "DeleteTransitGatewayClientVpnAttachment"
)
DeleteTransitGatewayConnect = Action("DeleteTransitGatewayConnect")
DeleteTransitGatewayConnectPeer = Action("DeleteTransitGatewayConnectPeer")
DeleteTransitGatewayMeteringPolicy = Action("DeleteTransitGatewayMeteringPolicy")
DeleteTransitGatewayMeteringPolicyEntry = Action(
    "DeleteTransitGatewayMeteringPolicyEntry"
)
DeleteTransitGatewayMulticastDomain = Action("DeleteTransitGatewayMulticastDomain")
DeleteTransitGatewayNetworkFunctionAttachment = Action(
    "DeleteTransitGatewayNetworkFunctionAttachment"
)
DeleteTransitGatewayPeeringAttachment = Action("DeleteTransitGatewayPeeringAttachment")
DeleteTransitGatewayPolicyTable = Action("DeleteTransitGatewayPolicyTable")
DeleteTransitGatewayPolicyTableEntry = Action("DeleteTransitGatewayPolicyTableEntry")
DeleteTransitGatewayPrefixListReference = Action(
    "DeleteTransitGatewayPrefixListReference"
)
DeleteTransitGatewayRoute = Action("DeleteTransitGatewayRoute")
DeleteTransitGatewayRouteTable = Action("DeleteTransitGatewayRouteTable")
DeleteTransitGatewayRouteTableAnnouncement = Action(
    "DeleteTransitGatewayRouteTableAnnouncement"
)
DeleteTransitGatewayVpcAttachment = Action("DeleteTransitGatewayVpcAttachment")
DeleteVerifiedAccessEndpoint = Action("DeleteVerifiedAccessEndpoint")
DeleteVerifiedAccessGroup = Action("DeleteVerifiedAccessGroup")
DeleteVerifiedAccessInstance = Action("DeleteVerifiedAccessInstance")
DeleteVerifiedAccessTrustProvider = Action("DeleteVerifiedAccessTrustProvider")
DeleteVolume = Action("DeleteVolume")
DeleteVpc = Action("DeleteVpc")
DeleteVpcBlockPublicAccessExclusion = Action("DeleteVpcBlockPublicAccessExclusion")
DeleteVpcEncryptionControl = Action("DeleteVpcEncryptionControl")
DeleteVpcEndpointConnectionNotifications = Action(
    "DeleteVpcEndpointConnectionNotifications"
)
DeleteVpcEndpointServiceConfigurations = Action(
    "DeleteVpcEndpointServiceConfigurations"
)
DeleteVpcEndpoints = Action("DeleteVpcEndpoints")
DeleteVpcPeeringConnection = Action("DeleteVpcPeeringConnection")
DeleteVpnConcentrator = Action("DeleteVpnConcentrator")
DeleteVpnConnection = Action("DeleteVpnConnection")
DeleteVpnConnectionRoute = Action("DeleteVpnConnectionRoute")
DeleteVpnGateway = Action("DeleteVpnGateway")
DeprovisionByoipCidr = Action("DeprovisionByoipCidr")
DeprovisionIpamByoasn = Action("DeprovisionIpamByoasn")
DeprovisionIpamPoolCidr = Action("DeprovisionIpamPoolCidr")
DeprovisionPublicIpv4PoolCidr = Action("DeprovisionPublicIpv4PoolCidr")
DeregisterImage = Action("DeregisterImage")
DeregisterInstanceEventNotificationAttributes = Action(
    "DeregisterInstanceEventNotificationAttributes"
)
DeregisterTransitGatewayMulticastGroupMembers = Action(
    "DeregisterTransitGatewayMulticastGroupMembers"
)
DeregisterTransitGatewayMulticastGroupSources = Action(
    "DeregisterTransitGatewayMulticastGroupSources"
)
DescribeAccountAttributes = Action("DescribeAccountAttributes")
DescribeAccountVpcEncryptionControl = Action("DescribeAccountVpcEncryptionControl")
DescribeAddressTransfers = Action("DescribeAddressTransfers")
DescribeAddresses = Action("DescribeAddresses")
DescribeAddressesAttribute = Action("DescribeAddressesAttribute")
DescribeAggregateIdFormat = Action("DescribeAggregateIdFormat")
DescribeApplicationStatus = Action("DescribeApplicationStatus")
DescribeApplicationStatusCheckAssociations = Action(
    "DescribeApplicationStatusCheckAssociations"
)
DescribeApplicationStatusChecks = Action("DescribeApplicationStatusChecks")
DescribeAvailabilityZones = Action("DescribeAvailabilityZones")
DescribeAwsNetworkPerformanceMetricSubscriptions = Action(
    "DescribeAwsNetworkPerformanceMetricSubscriptions"
)
DescribeBundleTasks = Action("DescribeBundleTasks")
DescribeByoipCidrs = Action("DescribeByoipCidrs")
DescribeCapacityBlockExtensionHistory = Action("DescribeCapacityBlockExtensionHistory")
DescribeCapacityBlockExtensionOfferings = Action(
    "DescribeCapacityBlockExtensionOfferings"
)
DescribeCapacityBlockOfferings = Action("DescribeCapacityBlockOfferings")
DescribeCapacityBlockStatus = Action("DescribeCapacityBlockStatus")
DescribeCapacityBlocks = Action("DescribeCapacityBlocks")
DescribeCapacityManagerDataExports = Action("DescribeCapacityManagerDataExports")
DescribeCapacityReservationBillingRequests = Action(
    "DescribeCapacityReservationBillingRequests"
)
DescribeCapacityReservationCancellationQuotes = Action(
    "DescribeCapacityReservationCancellationQuotes"
)
DescribeCapacityReservationDateChangeQuotes = Action(
    "DescribeCapacityReservationDateChangeQuotes"
)
DescribeCapacityReservationFleets = Action("DescribeCapacityReservationFleets")
DescribeCapacityReservationTopology = Action("DescribeCapacityReservationTopology")
DescribeCapacityReservations = Action("DescribeCapacityReservations")
DescribeCarrierGateways = Action("DescribeCarrierGateways")
DescribeClassicLinkInstances = Action("DescribeClassicLinkInstances")
DescribeClientVpnAuthorizationRules = Action("DescribeClientVpnAuthorizationRules")
DescribeClientVpnConnections = Action("DescribeClientVpnConnections")
DescribeClientVpnEndpoints = Action("DescribeClientVpnEndpoints")
DescribeClientVpnRoutes = Action("DescribeClientVpnRoutes")
DescribeClientVpnTargetNetworks = Action("DescribeClientVpnTargetNetworks")
DescribeCoipPools = Action("DescribeCoipPools")
DescribeConversionTasks = Action("DescribeConversionTasks")
DescribeCustomerGateways = Action("DescribeCustomerGateways")
DescribeDeclarativePoliciesReports = Action("DescribeDeclarativePoliciesReports")
DescribeDhcpOptions = Action("DescribeDhcpOptions")
DescribeEgressOnlyInternetGateways = Action("DescribeEgressOnlyInternetGateways")
DescribeElasticGpus = Action("DescribeElasticGpus")
DescribeExportImageTasks = Action("DescribeExportImageTasks")
DescribeExportTasks = Action("DescribeExportTasks")
DescribeFastLaunchImages = Action("DescribeFastLaunchImages")
DescribeFastSnapshotRestores = Action("DescribeFastSnapshotRestores")
DescribeFleetHistory = Action("DescribeFleetHistory")
DescribeFleetInstances = Action("DescribeFleetInstances")
DescribeFleets = Action("DescribeFleets")
DescribeFlowLogs = Action("DescribeFlowLogs")
DescribeFpgaImageAttribute = Action("DescribeFpgaImageAttribute")
DescribeFpgaImages = Action("DescribeFpgaImages")
DescribeHostReservationOfferings = Action("DescribeHostReservationOfferings")
DescribeHostReservations = Action("DescribeHostReservations")
DescribeHosts = Action("DescribeHosts")
DescribeIamInstanceProfileAssociations = Action(
    "DescribeIamInstanceProfileAssociations"
)
DescribeIdFormat = Action("DescribeIdFormat")
DescribeIdentityIdFormat = Action("DescribeIdentityIdFormat")
DescribeImageAttribute = Action("DescribeImageAttribute")
DescribeImageReferences = Action("DescribeImageReferences")
DescribeImageUsageReportEntries = Action("DescribeImageUsageReportEntries")
DescribeImageUsageReports = Action("DescribeImageUsageReports")
DescribeImages = Action("DescribeImages")
DescribeImportImageTasks = Action("DescribeImportImageTasks")
DescribeImportSnapshotTasks = Action("DescribeImportSnapshotTasks")
DescribeInstanceAttribute = Action("DescribeInstanceAttribute")
DescribeInstanceConnectEndpoints = Action("DescribeInstanceConnectEndpoints")
DescribeInstanceCreditSpecifications = Action("DescribeInstanceCreditSpecifications")
DescribeInstanceEventNotificationAttributes = Action(
    "DescribeInstanceEventNotificationAttributes"
)
DescribeInstanceEventWindows = Action("DescribeInstanceEventWindows")
DescribeInstanceImageMetadata = Action("DescribeInstanceImageMetadata")
DescribeInstanceSqlHaHistoryStates = Action("DescribeInstanceSqlHaHistoryStates")
DescribeInstanceSqlHaStates = Action("DescribeInstanceSqlHaStates")
DescribeInstanceStatus = Action("DescribeInstanceStatus")
DescribeInstanceTopology = Action("DescribeInstanceTopology")
DescribeInstanceTypeOfferings = Action("DescribeInstanceTypeOfferings")
DescribeInstanceTypes = Action("DescribeInstanceTypes")
DescribeInstances = Action("DescribeInstances")
DescribeInternetGateways = Action("DescribeInternetGateways")
DescribeIpamByoasn = Action("DescribeIpamByoasn")
DescribeIpamExternalResourceVerificationTokens = Action(
    "DescribeIpamExternalResourceVerificationTokens"
)
DescribeIpamInternetRegistryAssociations = Action(
    "DescribeIpamInternetRegistryAssociations"
)
DescribeIpamPolicies = Action("DescribeIpamPolicies")
DescribeIpamPoolAllocations = Action("DescribeIpamPoolAllocations")
DescribeIpamPools = Action("DescribeIpamPools")
DescribeIpamPrefixListResolverTargets = Action("DescribeIpamPrefixListResolverTargets")
DescribeIpamPrefixListResolvers = Action("DescribeIpamPrefixListResolvers")
DescribeIpamResourceDiscoveries = Action("DescribeIpamResourceDiscoveries")
DescribeIpamResourceDiscoveryAssociations = Action(
    "DescribeIpamResourceDiscoveryAssociations"
)
DescribeIpamScopes = Action("DescribeIpamScopes")
DescribeIpams = Action("DescribeIpams")
DescribeIpv6Pools = Action("DescribeIpv6Pools")
DescribeKeyPairs = Action("DescribeKeyPairs")
DescribeLaunchTemplateVersions = Action("DescribeLaunchTemplateVersions")
DescribeLaunchTemplates = Action("DescribeLaunchTemplates")
DescribeLocalGatewayRouteTablePermissions = Action(
    "DescribeLocalGatewayRouteTablePermissions"
)
DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations = Action(
    "DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations"
)
DescribeLocalGatewayRouteTableVpcAssociations = Action(
    "DescribeLocalGatewayRouteTableVpcAssociations"
)
DescribeLocalGatewayRouteTables = Action("DescribeLocalGatewayRouteTables")
DescribeLocalGatewayVirtualInterfaceGroups = Action(
    "DescribeLocalGatewayVirtualInterfaceGroups"
)
DescribeLocalGatewayVirtualInterfaces = Action("DescribeLocalGatewayVirtualInterfaces")
DescribeLocalGateways = Action("DescribeLocalGateways")
DescribeLockedSnapshots = Action("DescribeLockedSnapshots")
DescribeMacHosts = Action("DescribeMacHosts")
DescribeMacModificationTasks = Action("DescribeMacModificationTasks")
DescribeManagedPrefixLists = Action("DescribeManagedPrefixLists")
DescribeMovingAddresses = Action("DescribeMovingAddresses")
DescribeNatGateways = Action("DescribeNatGateways")
DescribeNetworkAcls = Action("DescribeNetworkAcls")
DescribeNetworkInsightsAccessScopeAnalyses = Action(
    "DescribeNetworkInsightsAccessScopeAnalyses"
)
DescribeNetworkInsightsAccessScopes = Action("DescribeNetworkInsightsAccessScopes")
DescribeNetworkInsightsAnalyses = Action("DescribeNetworkInsightsAnalyses")
DescribeNetworkInsightsPaths = Action("DescribeNetworkInsightsPaths")
DescribeNetworkInterfaceAttribute = Action("DescribeNetworkInterfaceAttribute")
DescribeNetworkInterfacePermissions = Action("DescribeNetworkInterfacePermissions")
DescribeNetworkInterfaces = Action("DescribeNetworkInterfaces")
DescribeOutpostLags = Action("DescribeOutpostLags")
DescribePlacementGroups = Action("DescribePlacementGroups")
DescribePrefixLists = Action("DescribePrefixLists")
DescribePrincipalIdFormat = Action("DescribePrincipalIdFormat")
DescribePublicIpv4Pools = Action("DescribePublicIpv4Pools")
DescribeRegions = Action("DescribeRegions")
DescribeReplaceRootVolumeTasks = Action("DescribeReplaceRootVolumeTasks")
DescribeReservedInstances = Action("DescribeReservedInstances")
DescribeReservedInstancesListings = Action("DescribeReservedInstancesListings")
DescribeReservedInstancesModifications = Action(
    "DescribeReservedInstancesModifications"
)
DescribeReservedInstancesOfferings = Action("DescribeReservedInstancesOfferings")
DescribeRouteServerEndpoints = Action("DescribeRouteServerEndpoints")
DescribeRouteServerPeers = Action("DescribeRouteServerPeers")
DescribeRouteServers = Action("DescribeRouteServers")
DescribeRouteTables = Action("DescribeRouteTables")
DescribeScheduledInstanceAvailability = Action("DescribeScheduledInstanceAvailability")
DescribeScheduledInstances = Action("DescribeScheduledInstances")
DescribeSecondaryInterfaces = Action("DescribeSecondaryInterfaces")
DescribeSecondaryNetworks = Action("DescribeSecondaryNetworks")
DescribeSecondarySubnets = Action("DescribeSecondarySubnets")
DescribeSecurityGroupReferences = Action("DescribeSecurityGroupReferences")
DescribeSecurityGroupRules = Action("DescribeSecurityGroupRules")
DescribeSecurityGroupVpcAssociations = Action("DescribeSecurityGroupVpcAssociations")
DescribeSecurityGroups = Action("DescribeSecurityGroups")
DescribeServiceLinkVirtualInterfaces = Action("DescribeServiceLinkVirtualInterfaces")
DescribeSnapshotAttribute = Action("DescribeSnapshotAttribute")
DescribeSnapshotTierStatus = Action("DescribeSnapshotTierStatus")
DescribeSnapshots = Action("DescribeSnapshots")
DescribeSpotDatafeedSubscription = Action("DescribeSpotDatafeedSubscription")
DescribeSpotFleetInstances = Action("DescribeSpotFleetInstances")
DescribeSpotFleetRequestHistory = Action("DescribeSpotFleetRequestHistory")
DescribeSpotFleetRequests = Action("DescribeSpotFleetRequests")
DescribeSpotInstanceRequests = Action("DescribeSpotInstanceRequests")
DescribeSpotPriceHistory = Action("DescribeSpotPriceHistory")
DescribeStaleSecurityGroups = Action("DescribeStaleSecurityGroups")
DescribeStoreImageTasks = Action("DescribeStoreImageTasks")
DescribeSubnets = Action("DescribeSubnets")
DescribeTags = Action("DescribeTags")
DescribeTrafficMirrorFilterRules = Action("DescribeTrafficMirrorFilterRules")
DescribeTrafficMirrorFilters = Action("DescribeTrafficMirrorFilters")
DescribeTrafficMirrorSessions = Action("DescribeTrafficMirrorSessions")
DescribeTrafficMirrorTargets = Action("DescribeTrafficMirrorTargets")
DescribeTransitGatewayAttachments = Action("DescribeTransitGatewayAttachments")
DescribeTransitGatewayConnectPeers = Action("DescribeTransitGatewayConnectPeers")
DescribeTransitGatewayConnects = Action("DescribeTransitGatewayConnects")
DescribeTransitGatewayMeteringPolicies = Action(
    "DescribeTransitGatewayMeteringPolicies"
)
DescribeTransitGatewayMulticastDomains = Action(
    "DescribeTransitGatewayMulticastDomains"
)
DescribeTransitGatewayNetworkFunctionAttachments = Action(
    "DescribeTransitGatewayNetworkFunctionAttachments"
)
DescribeTransitGatewayPeeringAttachments = Action(
    "DescribeTransitGatewayPeeringAttachments"
)
DescribeTransitGatewayPolicyTables = Action("DescribeTransitGatewayPolicyTables")
DescribeTransitGatewayRouteTableAnnouncements = Action(
    "DescribeTransitGatewayRouteTableAnnouncements"
)
DescribeTransitGatewayRouteTables = Action("DescribeTransitGatewayRouteTables")
DescribeTransitGatewayVpcAttachments = Action("DescribeTransitGatewayVpcAttachments")
DescribeTransitGateways = Action("DescribeTransitGateways")
DescribeTrunkInterfaceAssociations = Action("DescribeTrunkInterfaceAssociations")
DescribeVerifiedAccessEndpoints = Action("DescribeVerifiedAccessEndpoints")
DescribeVerifiedAccessGroups = Action("DescribeVerifiedAccessGroups")
DescribeVerifiedAccessInstanceLoggingConfigurations = Action(
    "DescribeVerifiedAccessInstanceLoggingConfigurations"
)
DescribeVerifiedAccessInstanceWebAclAssociations = Action(
    "DescribeVerifiedAccessInstanceWebAclAssociations"
)
DescribeVerifiedAccessInstances = Action("DescribeVerifiedAccessInstances")
DescribeVerifiedAccessTrustProviders = Action("DescribeVerifiedAccessTrustProviders")
DescribeVolumeAttribute = Action("DescribeVolumeAttribute")
DescribeVolumeStatus = Action("DescribeVolumeStatus")
DescribeVolumes = Action("DescribeVolumes")
DescribeVolumesModifications = Action("DescribeVolumesModifications")
DescribeVpcAttribute = Action("DescribeVpcAttribute")
DescribeVpcBlockPublicAccessExclusions = Action(
    "DescribeVpcBlockPublicAccessExclusions"
)
DescribeVpcBlockPublicAccessOptions = Action("DescribeVpcBlockPublicAccessOptions")
DescribeVpcClassicLink = Action("DescribeVpcClassicLink")
DescribeVpcClassicLinkDnsSupport = Action("DescribeVpcClassicLinkDnsSupport")
DescribeVpcEncryptionControls = Action("DescribeVpcEncryptionControls")
DescribeVpcEndpointAssociations = Action("DescribeVpcEndpointAssociations")
DescribeVpcEndpointConnectionNotifications = Action(
    "DescribeVpcEndpointConnectionNotifications"
)
DescribeVpcEndpointConnections = Action("DescribeVpcEndpointConnections")
DescribeVpcEndpointServiceConfigurations = Action(
    "DescribeVpcEndpointServiceConfigurations"
)
DescribeVpcEndpointServicePermissions = Action("DescribeVpcEndpointServicePermissions")
DescribeVpcEndpointServices = Action("DescribeVpcEndpointServices")
DescribeVpcEndpoints = Action("DescribeVpcEndpoints")
DescribeVpcPeeringConnections = Action("DescribeVpcPeeringConnections")
DescribeVpcs = Action("DescribeVpcs")
DescribeVpnConcentrators = Action("DescribeVpnConcentrators")
DescribeVpnConnections = Action("DescribeVpnConnections")
DescribeVpnGateways = Action("DescribeVpnGateways")
DetachApplianceFromNatGateway = Action("DetachApplianceFromNatGateway")
DetachClassicLinkVpc = Action("DetachClassicLinkVpc")
DetachImageWatermark = Action("DetachImageWatermark")
DetachInternetGateway = Action("DetachInternetGateway")
DetachNetworkInterface = Action("DetachNetworkInterface")
DetachResourcesFromPlacementGroup = Action("DetachResourcesFromPlacementGroup")
DetachVerifiedAccessTrustProvider = Action("DetachVerifiedAccessTrustProvider")
DetachVolume = Action("DetachVolume")
DetachVpnGateway = Action("DetachVpnGateway")
DisableAddressTransfer = Action("DisableAddressTransfer")
DisableAllowedImagesSettings = Action("DisableAllowedImagesSettings")
DisableApplicationStatusCheckSuppression = Action(
    "DisableApplicationStatusCheckSuppression"
)
DisableAwsNetworkPerformanceMetricSubscription = Action(
    "DisableAwsNetworkPerformanceMetricSubscription"
)
DisableCapacityManager = Action("DisableCapacityManager")
DisableEbsEncryptionByDefault = Action("DisableEbsEncryptionByDefault")
DisableFastLaunch = Action("DisableFastLaunch")
DisableFastSnapshotRestores = Action("DisableFastSnapshotRestores")
DisableImage = Action("DisableImage")
DisableImageBlockPublicAccess = Action("DisableImageBlockPublicAccess")
DisableImageDeprecation = Action("DisableImageDeprecation")
DisableImageDeregistrationProtection = Action("DisableImageDeregistrationProtection")
DisableInstanceSqlHaStandbyDetections = Action("DisableInstanceSqlHaStandbyDetections")
DisableIpamOrganizationAdminAccount = Action("DisableIpamOrganizationAdminAccount")
DisableIpamPolicy = Action("DisableIpamPolicy")
DisableRouteServerPropagation = Action("DisableRouteServerPropagation")
DisableSerialConsoleAccess = Action("DisableSerialConsoleAccess")
DisableSnapshotBlockPublicAccess = Action("DisableSnapshotBlockPublicAccess")
DisableTransitGatewayRouteTablePropagation = Action(
    "DisableTransitGatewayRouteTablePropagation"
)
DisableVgwRoutePropagation = Action("DisableVgwRoutePropagation")
DisableVpcClassicLink = Action("DisableVpcClassicLink")
DisableVpcClassicLinkDnsSupport = Action("DisableVpcClassicLinkDnsSupport")
DisassociateAddress = Action("DisassociateAddress")
DisassociateApplicationStatusCheck = Action("DisassociateApplicationStatusCheck")
DisassociateCapacityReservationBillingOwner = Action(
    "DisassociateCapacityReservationBillingOwner"
)
DisassociateClientVpnTargetNetwork = Action("DisassociateClientVpnTargetNetwork")
DisassociateEnclaveCertificateIamRole = Action("DisassociateEnclaveCertificateIamRole")
DisassociateIamInstanceProfile = Action("DisassociateIamInstanceProfile")
DisassociateInstanceEventWindow = Action("DisassociateInstanceEventWindow")
DisassociateIpamByoasn = Action("DisassociateIpamByoasn")
DisassociateIpamResourceDiscovery = Action("DisassociateIpamResourceDiscovery")
DisassociateNatGatewayAddress = Action("DisassociateNatGatewayAddress")
DisassociateRouteServer = Action("DisassociateRouteServer")
DisassociateRouteTable = Action("DisassociateRouteTable")
DisassociateSecurityGroupVpc = Action("DisassociateSecurityGroupVpc")
DisassociateSubnetCidrBlock = Action("DisassociateSubnetCidrBlock")
DisassociateTransitGatewayMulticastDomain = Action(
    "DisassociateTransitGatewayMulticastDomain"
)
DisassociateTransitGatewayPolicyTable = Action("DisassociateTransitGatewayPolicyTable")
DisassociateTransitGatewayRouteTable = Action("DisassociateTransitGatewayRouteTable")
DisassociateTrunkInterface = Action("DisassociateTrunkInterface")
DisassociateVerifiedAccessInstanceWebAcl = Action(
    "DisassociateVerifiedAccessInstanceWebAcl"
)
DisassociateVpcCidrBlock = Action("DisassociateVpcCidrBlock")
EnableAddressTransfer = Action("EnableAddressTransfer")
EnableAllowedImagesSettings = Action("EnableAllowedImagesSettings")
EnableApplicationStatusCheckSuppression = Action(
    "EnableApplicationStatusCheckSuppression"
)
EnableAwsNetworkPerformanceMetricSubscription = Action(
    "EnableAwsNetworkPerformanceMetricSubscription"
)
EnableCapacityManager = Action("EnableCapacityManager")
EnableEbsEncryptionByDefault = Action("EnableEbsEncryptionByDefault")
EnableFastLaunch = Action("EnableFastLaunch")
EnableFastSnapshotRestores = Action("EnableFastSnapshotRestores")
EnableImage = Action("EnableImage")
EnableImageBlockPublicAccess = Action("EnableImageBlockPublicAccess")
EnableImageDeprecation = Action("EnableImageDeprecation")
EnableImageDeregistrationProtection = Action("EnableImageDeregistrationProtection")
EnableInstanceSqlHaStandbyDetections = Action("EnableInstanceSqlHaStandbyDetections")
EnableIpamInternetRegistryAssociation = Action("EnableIpamInternetRegistryAssociation")
EnableIpamOrganizationAdminAccount = Action("EnableIpamOrganizationAdminAccount")
EnableIpamPolicy = Action("EnableIpamPolicy")
EnableReachabilityAnalyzerOrganizationSharing = Action(
    "EnableReachabilityAnalyzerOrganizationSharing"
)
EnableRouteServerPropagation = Action("EnableRouteServerPropagation")
EnableSerialConsoleAccess = Action("EnableSerialConsoleAccess")
EnableSnapshotBlockPublicAccess = Action("EnableSnapshotBlockPublicAccess")
EnableTransitGatewayRouteTablePropagation = Action(
    "EnableTransitGatewayRouteTablePropagation"
)
EnableVgwRoutePropagation = Action("EnableVgwRoutePropagation")
EnableVolumeIO = Action("EnableVolumeIO")
EnableVpcClassicLink = Action("EnableVpcClassicLink")
EnableVpcClassicLinkDnsSupport = Action("EnableVpcClassicLinkDnsSupport")
ExportClientVpnClientCertificateRevocationList = Action(
    "ExportClientVpnClientCertificateRevocationList"
)
ExportClientVpnClientConfiguration = Action("ExportClientVpnClientConfiguration")
ExportImage = Action("ExportImage")
ExportTransitGatewayRoutes = Action("ExportTransitGatewayRoutes")
ExportVerifiedAccessInstanceClientConfiguration = Action(
    "ExportVerifiedAccessInstanceClientConfiguration"
)
FailoverVolumes = Action("FailoverVolumes")
GetActiveVpnTunnelStatus = Action("GetActiveVpnTunnelStatus")
GetAllowedImagesSettings = Action("GetAllowedImagesSettings")
GetAssociatedEnclaveCertificateIamRoles = Action(
    "GetAssociatedEnclaveCertificateIamRoles"
)
GetAssociatedIpv6PoolCidrs = Action("GetAssociatedIpv6PoolCidrs")
GetAwsNetworkPerformanceData = Action("GetAwsNetworkPerformanceData")
GetCapacityManagerAttributes = Action("GetCapacityManagerAttributes")
GetCapacityManagerMetricData = Action("GetCapacityManagerMetricData")
GetCapacityManagerMetricDimensions = Action("GetCapacityManagerMetricDimensions")
GetCapacityManagerMonitoredTagKeys = Action("GetCapacityManagerMonitoredTagKeys")
GetCapacityReservationUsage = Action("GetCapacityReservationUsage")
GetClientVpnEndpointAuthorizationPolicy = Action(
    "GetClientVpnEndpointAuthorizationPolicy"
)
GetCoipPoolUsage = Action("GetCoipPoolUsage")
GetConsoleOutput = Action("GetConsoleOutput")
GetConsoleScreenshot = Action("GetConsoleScreenshot")
GetDeclarativePoliciesReportSummary = Action("GetDeclarativePoliciesReportSummary")
GetDefaultCreditSpecification = Action("GetDefaultCreditSpecification")
GetEbsDefaultKmsKeyId = Action("GetEbsDefaultKmsKeyId")
GetEbsEncryptionByDefault = Action("GetEbsEncryptionByDefault")
GetEnabledIpamPolicy = Action("GetEnabledIpamPolicy")
GetFlowLogsIntegrationTemplate = Action("GetFlowLogsIntegrationTemplate")
GetGroupsForCapacityReservation = Action("GetGroupsForCapacityReservation")
GetHostReservationPurchasePreview = Action("GetHostReservationPurchasePreview")
GetImageAncestry = Action("GetImageAncestry")
GetImageBlockPublicAccessState = Action("GetImageBlockPublicAccessState")
GetImageFindings = Action("GetImageFindings")
GetInstanceMetadataDefaults = Action("GetInstanceMetadataDefaults")
GetInstanceTpmEkPub = Action("GetInstanceTpmEkPub")
GetInstanceTypesFromInstanceRequirements = Action(
    "GetInstanceTypesFromInstanceRequirements"
)
GetInstanceUefiData = Action("GetInstanceUefiData")
GetIpamAddressHistory = Action("GetIpamAddressHistory")
GetIpamDiscoveredAccounts = Action("GetIpamDiscoveredAccounts")
GetIpamDiscoveredPublicAddresses = Action("GetIpamDiscoveredPublicAddresses")
GetIpamDiscoveredResourceCidrs = Action("GetIpamDiscoveredResourceCidrs")
GetIpamDiscoveredRoutes = Action("GetIpamDiscoveredRoutes")
GetIpamInternetRegistryAssociationAsns = Action(
    "GetIpamInternetRegistryAssociationAsns"
)
GetIpamInternetRegistryAssociationCidrs = Action(
    "GetIpamInternetRegistryAssociationCidrs"
)
GetIpamPolicyAllocationRules = Action("GetIpamPolicyAllocationRules")
GetIpamPolicyOrganizationTargets = Action("GetIpamPolicyOrganizationTargets")
GetIpamPoolAllocations = Action("GetIpamPoolAllocations")
GetIpamPoolCidrs = Action("GetIpamPoolCidrs")
GetIpamPrefixListResolverRules = Action("GetIpamPrefixListResolverRules")
GetIpamPrefixListResolverVersionEntries = Action(
    "GetIpamPrefixListResolverVersionEntries"
)
GetIpamPrefixListResolverVersions = Action("GetIpamPrefixListResolverVersions")
GetIpamResourceCidrs = Action("GetIpamResourceCidrs")
GetIpamRouteOriginAuthorizations = Action("GetIpamRouteOriginAuthorizations")
GetIpamRouteProtectionFindings = Action("GetIpamRouteProtectionFindings")
GetIpamRoutingPolicyRegistrationDeltas = Action(
    "GetIpamRoutingPolicyRegistrationDeltas"
)
GetIpamRoutingPolicyRegistrations = Action("GetIpamRoutingPolicyRegistrations")
GetLaunchTemplateData = Action("GetLaunchTemplateData")
GetManagedPrefixListAssociations = Action("GetManagedPrefixListAssociations")
GetManagedPrefixListEntries = Action("GetManagedPrefixListEntries")
GetManagedResourceVisibility = Action("GetManagedResourceVisibility")
GetNetworkInsightsAccessScopeAnalysisFindings = Action(
    "GetNetworkInsightsAccessScopeAnalysisFindings"
)
GetNetworkInsightsAccessScopeContent = Action("GetNetworkInsightsAccessScopeContent")
GetPasswordData = Action("GetPasswordData")
GetReservedInstancesExchangeQuote = Action("GetReservedInstancesExchangeQuote")
GetResourcePolicy = Action("GetResourcePolicy")
GetRouteServerAssociations = Action("GetRouteServerAssociations")
GetRouteServerPropagations = Action("GetRouteServerPropagations")
GetRouteServerRoutingDatabase = Action("GetRouteServerRoutingDatabase")
GetSecurityGroupsForVpc = Action("GetSecurityGroupsForVpc")
GetSerialConsoleAccessStatus = Action("GetSerialConsoleAccessStatus")
GetSnapshotBlockPublicAccessState = Action("GetSnapshotBlockPublicAccessState")
GetSpotPlacementScores = Action("GetSpotPlacementScores")
GetSubnetCidrReservations = Action("GetSubnetCidrReservations")
GetTransitGatewayAttachmentNatConfiguration = Action(
    "GetTransitGatewayAttachmentNatConfiguration"
)
GetTransitGatewayAttachmentPropagations = Action(
    "GetTransitGatewayAttachmentPropagations"
)
GetTransitGatewayMeteringPolicyEntries = Action(
    "GetTransitGatewayMeteringPolicyEntries"
)
GetTransitGatewayMulticastDomainAssociations = Action(
    "GetTransitGatewayMulticastDomainAssociations"
)
GetTransitGatewayPolicyTableAssociations = Action(
    "GetTransitGatewayPolicyTableAssociations"
)
GetTransitGatewayPolicyTableEntries = Action("GetTransitGatewayPolicyTableEntries")
GetTransitGatewayPrefixListReferences = Action("GetTransitGatewayPrefixListReferences")
GetTransitGatewayRouteTableAssociations = Action(
    "GetTransitGatewayRouteTableAssociations"
)
GetTransitGatewayRouteTablePropagations = Action(
    "GetTransitGatewayRouteTablePropagations"
)
GetVerifiedAccessEndpointPolicy = Action("GetVerifiedAccessEndpointPolicy")
GetVerifiedAccessEndpointTargets = Action("GetVerifiedAccessEndpointTargets")
GetVerifiedAccessGroupPolicy = Action("GetVerifiedAccessGroupPolicy")
GetVerifiedAccessInstanceWebAcl = Action("GetVerifiedAccessInstanceWebAcl")
GetVpcResourcesBlockingEncryptionEnforcement = Action(
    "GetVpcResourcesBlockingEncryptionEnforcement"
)
GetVpnConnectionDeviceSampleConfiguration = Action(
    "GetVpnConnectionDeviceSampleConfiguration"
)
GetVpnConnectionDeviceTypes = Action("GetVpnConnectionDeviceTypes")
GetVpnTunnelReplacementStatus = Action("GetVpnTunnelReplacementStatus")
ImportByoipCidrToIpam = Action("ImportByoipCidrToIpam")
ImportClientVpnClientCertificateRevocationList = Action(
    "ImportClientVpnClientCertificateRevocationList"
)
ImportImage = Action("ImportImage")
ImportInstance = Action("ImportInstance")
ImportKeyPair = Action("ImportKeyPair")
ImportSnapshot = Action("ImportSnapshot")
ImportVolume = Action("ImportVolume")
InjectApiError = Action("InjectApiError")
InjectVolumeIOLatency = Action("InjectVolumeIOLatency")
ListImagesInRecycleBin = Action("ListImagesInRecycleBin")
ListSnapshotsInRecycleBin = Action("ListSnapshotsInRecycleBin")
ListVolumesInRecycleBin = Action("ListVolumesInRecycleBin")
LockSnapshot = Action("LockSnapshot")
ModifyAccountVpcEncryptionControl = Action("ModifyAccountVpcEncryptionControl")
ModifyAddressAttribute = Action("ModifyAddressAttribute")
ModifyApplicationStatusCheck = Action("ModifyApplicationStatusCheck")
ModifyAvailabilityZoneGroup = Action("ModifyAvailabilityZoneGroup")
ModifyCapacityReservation = Action("ModifyCapacityReservation")
ModifyCapacityReservationFleet = Action("ModifyCapacityReservationFleet")
ModifyClientVpnEndpoint = Action("ModifyClientVpnEndpoint")
ModifyClientVpnEndpointAuthorizationPolicy = Action(
    "ModifyClientVpnEndpointAuthorizationPolicy"
)
ModifyDefaultCreditSpecification = Action("ModifyDefaultCreditSpecification")
ModifyEbsDefaultKmsKeyId = Action("ModifyEbsDefaultKmsKeyId")
ModifyFleet = Action("ModifyFleet")
ModifyFpgaImageAttribute = Action("ModifyFpgaImageAttribute")
ModifyHosts = Action("ModifyHosts")
ModifyIdFormat = Action("ModifyIdFormat")
ModifyIdentityIdFormat = Action("ModifyIdentityIdFormat")
ModifyImageAttribute = Action("ModifyImageAttribute")
ModifyInstanceAttribute = Action("ModifyInstanceAttribute")
ModifyInstanceCapacityReservationAttributes = Action(
    "ModifyInstanceCapacityReservationAttributes"
)
ModifyInstanceConnectEndpoint = Action("ModifyInstanceConnectEndpoint")
ModifyInstanceCpuOptions = Action("ModifyInstanceCpuOptions")
ModifyInstanceCreditSpecification = Action("ModifyInstanceCreditSpecification")
ModifyInstanceEventStartTime = Action("ModifyInstanceEventStartTime")
ModifyInstanceEventWindow = Action("ModifyInstanceEventWindow")
ModifyInstanceMaintenanceOptions = Action("ModifyInstanceMaintenanceOptions")
ModifyInstanceMetadataDefaults = Action("ModifyInstanceMetadataDefaults")
ModifyInstanceMetadataOptions = Action("ModifyInstanceMetadataOptions")
ModifyInstanceNetworkPerformanceOptions = Action(
    "ModifyInstanceNetworkPerformanceOptions"
)
ModifyInstancePlacement = Action("ModifyInstancePlacement")
ModifyIpam = Action("ModifyIpam")
ModifyIpamPolicyAllocationRules = Action("ModifyIpamPolicyAllocationRules")
ModifyIpamPool = Action("ModifyIpamPool")
ModifyIpamPoolAllocation = Action("ModifyIpamPoolAllocation")
ModifyIpamPrefixListResolver = Action("ModifyIpamPrefixListResolver")
ModifyIpamPrefixListResolverTarget = Action("ModifyIpamPrefixListResolverTarget")
ModifyIpamResourceCidr = Action("ModifyIpamResourceCidr")
ModifyIpamResourceDiscovery = Action("ModifyIpamResourceDiscovery")
ModifyIpamRoutingPolicyRegistration = Action("ModifyIpamRoutingPolicyRegistration")
ModifyIpamScope = Action("ModifyIpamScope")
ModifyLaunchTemplate = Action("ModifyLaunchTemplate")
ModifyLocalGatewayRoute = Action("ModifyLocalGatewayRoute")
ModifyManagedPrefixList = Action("ModifyManagedPrefixList")
ModifyManagedResourceVisibility = Action("ModifyManagedResourceVisibility")
ModifyNetworkInterfaceAttribute = Action("ModifyNetworkInterfaceAttribute")
ModifyOdbNetworkPeering = Action("ModifyOdbNetworkPeering")
ModifyPrivateDnsNameOptions = Action("ModifyPrivateDnsNameOptions")
ModifyPublicIpDnsNameOptions = Action("ModifyPublicIpDnsNameOptions")
ModifyReservedInstances = Action("ModifyReservedInstances")
ModifyRouteServer = Action("ModifyRouteServer")
ModifySecurityGroupRules = Action("ModifySecurityGroupRules")
ModifySnapshotAttribute = Action("ModifySnapshotAttribute")
ModifySnapshotTier = Action("ModifySnapshotTier")
ModifySpotFleetRequest = Action("ModifySpotFleetRequest")
ModifySubnetAttribute = Action("ModifySubnetAttribute")
ModifyTrafficMirrorFilterNetworkServices = Action(
    "ModifyTrafficMirrorFilterNetworkServices"
)
ModifyTrafficMirrorFilterRule = Action("ModifyTrafficMirrorFilterRule")
ModifyTrafficMirrorSession = Action("ModifyTrafficMirrorSession")
ModifyTransitGateway = Action("ModifyTransitGateway")
ModifyTransitGatewayAttachmentNatConfiguration = Action(
    "ModifyTransitGatewayAttachmentNatConfiguration"
)
ModifyTransitGatewayMeteringPolicy = Action("ModifyTransitGatewayMeteringPolicy")
ModifyTransitGatewayNetworkFunctionAttachment = Action(
    "ModifyTransitGatewayNetworkFunctionAttachment"
)
ModifyTransitGatewayPolicyTableEntry = Action("ModifyTransitGatewayPolicyTableEntry")
ModifyTransitGatewayPrefixListReference = Action(
    "ModifyTransitGatewayPrefixListReference"
)
ModifyTransitGatewayVpcAttachment = Action("ModifyTransitGatewayVpcAttachment")
ModifyVerifiedAccessEndpoint = Action("ModifyVerifiedAccessEndpoint")
ModifyVerifiedAccessEndpointPolicy = Action("ModifyVerifiedAccessEndpointPolicy")
ModifyVerifiedAccessGroup = Action("ModifyVerifiedAccessGroup")
ModifyVerifiedAccessGroupPolicy = Action("ModifyVerifiedAccessGroupPolicy")
ModifyVerifiedAccessInstance = Action("ModifyVerifiedAccessInstance")
ModifyVerifiedAccessInstanceLoggingConfiguration = Action(
    "ModifyVerifiedAccessInstanceLoggingConfiguration"
)
ModifyVerifiedAccessTrustProvider = Action("ModifyVerifiedAccessTrustProvider")
ModifyVolume = Action("ModifyVolume")
ModifyVolumeAttribute = Action("ModifyVolumeAttribute")
ModifyVpcAttribute = Action("ModifyVpcAttribute")
ModifyVpcBlockPublicAccessExclusion = Action("ModifyVpcBlockPublicAccessExclusion")
ModifyVpcBlockPublicAccessOptions = Action("ModifyVpcBlockPublicAccessOptions")
ModifyVpcEncryptionControl = Action("ModifyVpcEncryptionControl")
ModifyVpcEndpoint = Action("ModifyVpcEndpoint")
ModifyVpcEndpointConnectionNotification = Action(
    "ModifyVpcEndpointConnectionNotification"
)
ModifyVpcEndpointPayerResponsibility = Action("ModifyVpcEndpointPayerResponsibility")
ModifyVpcEndpointServiceConfiguration = Action("ModifyVpcEndpointServiceConfiguration")
ModifyVpcEndpointServicePayerResponsibility = Action(
    "ModifyVpcEndpointServicePayerResponsibility"
)
ModifyVpcEndpointServicePermissions = Action("ModifyVpcEndpointServicePermissions")
ModifyVpcPeeringConnectionOptions = Action("ModifyVpcPeeringConnectionOptions")
ModifyVpcTenancy = Action("ModifyVpcTenancy")
ModifyVpnConnection = Action("ModifyVpnConnection")
ModifyVpnConnectionOptions = Action("ModifyVpnConnectionOptions")
ModifyVpnTunnelCertificate = Action("ModifyVpnTunnelCertificate")
ModifyVpnTunnelOptions = Action("ModifyVpnTunnelOptions")
MonitorInstances = Action("MonitorInstances")
MoveAddressToVpc = Action("MoveAddressToVpc")
MoveByoipCidrToIpam = Action("MoveByoipCidrToIpam")
MoveCapacityReservationInstances = Action("MoveCapacityReservationInstances")
PauseVolumeIO = Action("PauseVolumeIO")
ProvisionByoipCidr = Action("ProvisionByoipCidr")
ProvisionIpamByoasn = Action("ProvisionIpamByoasn")
ProvisionIpamPoolCidr = Action("ProvisionIpamPoolCidr")
ProvisionPublicIpv4PoolCidr = Action("ProvisionPublicIpv4PoolCidr")
PurchaseCapacityBlock = Action("PurchaseCapacityBlock")
PurchaseCapacityBlockExtension = Action("PurchaseCapacityBlockExtension")
PurchaseHostReservation = Action("PurchaseHostReservation")
PurchaseReservedInstancesOffering = Action("PurchaseReservedInstancesOffering")
PurchaseScheduledInstances = Action("PurchaseScheduledInstances")
PutResourcePolicy = Action("PutResourcePolicy")
RebootInstances = Action("RebootInstances")
RegisterImage = Action("RegisterImage")
RegisterInstanceEventNotificationAttributes = Action(
    "RegisterInstanceEventNotificationAttributes"
)
RegisterTransitGatewayMulticastGroupMembers = Action(
    "RegisterTransitGatewayMulticastGroupMembers"
)
RegisterTransitGatewayMulticastGroupSources = Action(
    "RegisterTransitGatewayMulticastGroupSources"
)
RejectCapacityReservationBillingOwnership = Action(
    "RejectCapacityReservationBillingOwnership"
)
RejectTransitGatewayClientVpnAttachment = Action(
    "RejectTransitGatewayClientVpnAttachment"
)
RejectTransitGatewayMulticastDomainAssociations = Action(
    "RejectTransitGatewayMulticastDomainAssociations"
)
RejectTransitGatewayPeeringAttachment = Action("RejectTransitGatewayPeeringAttachment")
RejectTransitGatewaySseConnectAttachment = Action(
    "RejectTransitGatewaySseConnectAttachment"
)
RejectTransitGatewayVpcAttachment = Action("RejectTransitGatewayVpcAttachment")
RejectVpcEndpointConnections = Action("RejectVpcEndpointConnections")
RejectVpcPeeringConnection = Action("RejectVpcPeeringConnection")
ReleaseAddress = Action("ReleaseAddress")
ReleaseHosts = Action("ReleaseHosts")
ReleaseIpamPoolAllocation = Action("ReleaseIpamPoolAllocation")
ReplaceIamInstanceProfileAssociation = Action("ReplaceIamInstanceProfileAssociation")
ReplaceImageCriteriaInAllowedImagesSettings = Action(
    "ReplaceImageCriteriaInAllowedImagesSettings"
)
ReplaceImageInstanceTypeSpecification = Action("ReplaceImageInstanceTypeSpecification")
ReplaceNetworkAclAssociation = Action("ReplaceNetworkAclAssociation")
ReplaceNetworkAclEntry = Action("ReplaceNetworkAclEntry")
ReplaceRoute = Action("ReplaceRoute")
ReplaceRouteTableAssociation = Action("ReplaceRouteTableAssociation")
ReplaceTransitGatewayRoute = Action("ReplaceTransitGatewayRoute")
ReplaceVpnTunnel = Action("ReplaceVpnTunnel")
ReportInstanceStatus = Action("ReportInstanceStatus")
RequestSpotFleet = Action("RequestSpotFleet")
RequestSpotInstances = Action("RequestSpotInstances")
ResetAddressAttribute = Action("ResetAddressAttribute")
ResetEbsDefaultKmsKeyId = Action("ResetEbsDefaultKmsKeyId")
ResetFpgaImageAttribute = Action("ResetFpgaImageAttribute")
ResetImageAttribute = Action("ResetImageAttribute")
ResetInstanceAttribute = Action("ResetInstanceAttribute")
ResetNetworkInterfaceAttribute = Action("ResetNetworkInterfaceAttribute")
ResetSnapshotAttribute = Action("ResetSnapshotAttribute")
RestoreAddressToClassic = Action("RestoreAddressToClassic")
RestoreImageFromRecycleBin = Action("RestoreImageFromRecycleBin")
RestoreManagedPrefixListVersion = Action("RestoreManagedPrefixListVersion")
RestoreSnapshotFromRecycleBin = Action("RestoreSnapshotFromRecycleBin")
RestoreSnapshotTier = Action("RestoreSnapshotTier")
RestoreVolumeFromRecycleBin = Action("RestoreVolumeFromRecycleBin")
RevokeClientVpnIngress = Action("RevokeClientVpnIngress")
RevokeSecurityGroupEgress = Action("RevokeSecurityGroupEgress")
RevokeSecurityGroupIngress = Action("RevokeSecurityGroupIngress")
RunInstances = Action("RunInstances")
RunScheduledInstances = Action("RunScheduledInstances")
SearchLocalGatewayRoutes = Action("SearchLocalGatewayRoutes")
SearchTransitGatewayMulticastGroups = Action("SearchTransitGatewayMulticastGroups")
SearchTransitGatewayRoutes = Action("SearchTransitGatewayRoutes")
SendDiagnosticInterrupt = Action("SendDiagnosticInterrupt")
SendSpotInstanceInterruptions = Action("SendSpotInstanceInterruptions")
StartDeclarativePoliciesReport = Action("StartDeclarativePoliciesReport")
StartInstances = Action("StartInstances")
StartNetworkInsightsAccessScopeAnalysis = Action(
    "StartNetworkInsightsAccessScopeAnalysis"
)
StartNetworkInsightsAnalysis = Action("StartNetworkInsightsAnalysis")
StartVpcEndpointServicePrivateDnsVerification = Action(
    "StartVpcEndpointServicePrivateDnsVerification"
)
StopInstances = Action("StopInstances")
TerminateClientVpnConnections = Action("TerminateClientVpnConnections")
TerminateInstances = Action("TerminateInstances")
UnassignIpv6Addresses = Action("UnassignIpv6Addresses")
UnassignPrivateIpAddresses = Action("UnassignPrivateIpAddresses")
UnassignPrivateNatGatewayAddress = Action("UnassignPrivateNatGatewayAddress")
UnlockSnapshot = Action("UnlockSnapshot")
UnmonitorInstances = Action("UnmonitorInstances")
UpdateCapacityManagerMonitoredTagKeys = Action("UpdateCapacityManagerMonitoredTagKeys")
UpdateCapacityManagerOrganizationsAccess = Action(
    "UpdateCapacityManagerOrganizationsAccess"
)
UpdateInterruptibleCapacityReservationAllocation = Action(
    "UpdateInterruptibleCapacityReservationAllocation"
)
UpdateSecurityGroupRuleDescriptionsEgress = Action(
    "UpdateSecurityGroupRuleDescriptionsEgress"
)
UpdateSecurityGroupRuleDescriptionsIngress = Action(
    "UpdateSecurityGroupRuleDescriptionsIngress"
)
ValidateSecurityGroupQuotasForInterface = Action(
    "ValidateSecurityGroupQuotasForInterface"
)
WithdrawByoipCidr = Action("WithdrawByoipCidr")
