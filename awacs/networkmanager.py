# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Network Manager"
prefix = "networkmanager"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcceptAttachment = Action("AcceptAttachment")
AssociateConnectPeer = Action("AssociateConnectPeer")
AssociateContextStore = Action("AssociateContextStore")
AssociateCustomerGateway = Action("AssociateCustomerGateway")
AssociateLink = Action("AssociateLink")
AssociateNetworkScopePrincipal = Action("AssociateNetworkScopePrincipal")
AssociateTransitGatewayConnectPeer = Action("AssociateTransitGatewayConnectPeer")
CreateConnectAttachment = Action("CreateConnectAttachment")
CreateConnectPeer = Action("CreateConnectPeer")
CreateConnection = Action("CreateConnection")
CreateContextStore = Action("CreateContextStore")
CreateCoreNetwork = Action("CreateCoreNetwork")
CreateCoreNetworkPrefixListAssociation = Action(
    "CreateCoreNetworkPrefixListAssociation"
)
CreateDevice = Action("CreateDevice")
CreateDirectConnectGatewayAttachment = Action("CreateDirectConnectGatewayAttachment")
CreateGlobalNetwork = Action("CreateGlobalNetwork")
CreateLink = Action("CreateLink")
CreateNetworkScope = Action("CreateNetworkScope")
CreateSite = Action("CreateSite")
CreateSiteToSiteVpnAttachment = Action("CreateSiteToSiteVpnAttachment")
CreateSseConnect = Action("CreateSseConnect")
CreateSseConnectAttachment = Action("CreateSseConnectAttachment")
CreateSseConnectTransitGatewayAttachment = Action(
    "CreateSseConnectTransitGatewayAttachment"
)
CreateTransitGatewayPeering = Action("CreateTransitGatewayPeering")
CreateTransitGatewayRouteTableAttachment = Action(
    "CreateTransitGatewayRouteTableAttachment"
)
CreateVpcAttachment = Action("CreateVpcAttachment")
DeleteAttachment = Action("DeleteAttachment")
DeleteConnectPeer = Action("DeleteConnectPeer")
DeleteConnection = Action("DeleteConnection")
DeleteContextStore = Action("DeleteContextStore")
DeleteCoreNetwork = Action("DeleteCoreNetwork")
DeleteCoreNetworkPolicyVersion = Action("DeleteCoreNetworkPolicyVersion")
DeleteCoreNetworkPrefixListAssociation = Action(
    "DeleteCoreNetworkPrefixListAssociation"
)
DeleteDevice = Action("DeleteDevice")
DeleteGlobalNetwork = Action("DeleteGlobalNetwork")
DeleteLink = Action("DeleteLink")
DeleteNetworkScope = Action("DeleteNetworkScope")
DeletePeering = Action("DeletePeering")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DeleteSite = Action("DeleteSite")
DeleteSseConnect = Action("DeleteSseConnect")
DeleteSseConnectTransitGatewayAttachment = Action(
    "DeleteSseConnectTransitGatewayAttachment"
)
DeregisterTransitGateway = Action("DeregisterTransitGateway")
DescribeGlobalNetworks = Action("DescribeGlobalNetworks")
DisassociateConnectPeer = Action("DisassociateConnectPeer")
DisassociateContextStore = Action("DisassociateContextStore")
DisassociateCustomerGateway = Action("DisassociateCustomerGateway")
DisassociateLink = Action("DisassociateLink")
DisassociateNetworkScopePrincipal = Action("DisassociateNetworkScopePrincipal")
DisassociateTransitGatewayConnectPeer = Action("DisassociateTransitGatewayConnectPeer")
ExecuteCoreNetworkChangeSet = Action("ExecuteCoreNetworkChangeSet")
GetConnectAttachment = Action("GetConnectAttachment")
GetConnectPeer = Action("GetConnectPeer")
GetConnectPeerAssociations = Action("GetConnectPeerAssociations")
GetConnections = Action("GetConnections")
GetContextStore = Action("GetContextStore")
GetContextStoreAssociation = Action("GetContextStoreAssociation")
GetContextVersion = Action("GetContextVersion")
GetCoreNetwork = Action("GetCoreNetwork")
GetCoreNetworkChangeEvents = Action("GetCoreNetworkChangeEvents")
GetCoreNetworkChangeSet = Action("GetCoreNetworkChangeSet")
GetCoreNetworkPolicy = Action("GetCoreNetworkPolicy")
GetCustomerGatewayAssociations = Action("GetCustomerGatewayAssociations")
GetDevices = Action("GetDevices")
GetDirectConnectGatewayAttachment = Action("GetDirectConnectGatewayAttachment")
GetLinkAssociations = Action("GetLinkAssociations")
GetLinks = Action("GetLinks")
GetNetworkResourceCounts = Action("GetNetworkResourceCounts")
GetNetworkResourceRelationships = Action("GetNetworkResourceRelationships")
GetNetworkResources = Action("GetNetworkResources")
GetNetworkRoutes = Action("GetNetworkRoutes")
GetNetworkScope = Action("GetNetworkScope")
GetNetworkTelemetry = Action("GetNetworkTelemetry")
GetResourcePolicy = Action("GetResourcePolicy")
GetRouteAnalysis = Action("GetRouteAnalysis")
GetSiteToSiteVpnAttachment = Action("GetSiteToSiteVpnAttachment")
GetSites = Action("GetSites")
GetSseConnect = Action("GetSseConnect")
GetSseConnectAttachment = Action("GetSseConnectAttachment")
GetSseConnectRoutes = Action("GetSseConnectRoutes")
GetSseConnectTransitGatewayAttachment = Action("GetSseConnectTransitGatewayAttachment")
GetTransitGatewayConnectPeerAssociations = Action(
    "GetTransitGatewayConnectPeerAssociations"
)
GetTransitGatewayPeering = Action("GetTransitGatewayPeering")
GetTransitGatewayRegistrations = Action("GetTransitGatewayRegistrations")
GetTransitGatewayRouteTableAttachment = Action("GetTransitGatewayRouteTableAttachment")
GetVpcAttachment = Action("GetVpcAttachment")
ListAttachmentNatConfigurations = Action("ListAttachmentNatConfigurations")
ListAttachmentRoutingPolicyAssociations = Action(
    "ListAttachmentRoutingPolicyAssociations"
)
ListAttachments = Action("ListAttachments")
ListConnectPeers = Action("ListConnectPeers")
ListContextChanges = Action("ListContextChanges")
ListContextStoreAssociations = Action("ListContextStoreAssociations")
ListContextStores = Action("ListContextStores")
ListContexts = Action("ListContexts")
ListCoreNetworkDryRunRoutes = Action("ListCoreNetworkDryRunRoutes")
ListCoreNetworkPolicyVersions = Action("ListCoreNetworkPolicyVersions")
ListCoreNetworkPrefixListAssociations = Action("ListCoreNetworkPrefixListAssociations")
ListCoreNetworkRoutingInformation = Action("ListCoreNetworkRoutingInformation")
ListCoreNetworks = Action("ListCoreNetworks")
ListFindings = Action("ListFindings")
ListNetworkScopePrincipals = Action("ListNetworkScopePrincipals")
ListNetworkScopes = Action("ListNetworkScopes")
ListOrganizationServiceAccessStatus = Action("ListOrganizationServiceAccessStatus")
ListPeerings = Action("ListPeerings")
ListSSERegions = Action("ListSSERegions")
ListSseConnectTransitGatewayAttachments = Action(
    "ListSseConnectTransitGatewayAttachments"
)
ListSseConnects = Action("ListSseConnects")
ListTagsForResource = Action("ListTagsForResource")
PutAttachmentRoutingPolicyLabel = Action("PutAttachmentRoutingPolicyLabel")
PutCoreNetworkPolicy = Action("PutCoreNetworkPolicy")
PutResourcePolicy = Action("PutResourcePolicy")
QueryTopology = Action("QueryTopology")
RegisterTransitGateway = Action("RegisterTransitGateway")
RejectAttachment = Action("RejectAttachment")
RemoveAttachmentRoutingPolicyLabel = Action("RemoveAttachmentRoutingPolicyLabel")
RestoreCoreNetworkPolicyVersion = Action("RestoreCoreNetworkPolicyVersion")
StartCoreNetworkPolicyDryRun = Action("StartCoreNetworkPolicyDryRun")
StartOrganizationServiceAccessUpdate = Action("StartOrganizationServiceAccessUpdate")
StartRouteAnalysis = Action("StartRouteAnalysis")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAttachmentNatConfiguration = Action("UpdateAttachmentNatConfiguration")
UpdateConnection = Action("UpdateConnection")
UpdateContextStore = Action("UpdateContextStore")
UpdateCoreNetwork = Action("UpdateCoreNetwork")
UpdateDevice = Action("UpdateDevice")
UpdateDirectConnectGatewayAttachment = Action("UpdateDirectConnectGatewayAttachment")
UpdateGlobalNetwork = Action("UpdateGlobalNetwork")
UpdateLink = Action("UpdateLink")
UpdateNetworkResourceMetadata = Action("UpdateNetworkResourceMetadata")
UpdateNetworkScope = Action("UpdateNetworkScope")
UpdateSite = Action("UpdateSite")
UpdateSseConnect = Action("UpdateSseConnect")
UpdateVpcAttachment = Action("UpdateVpcAttachment")
