# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Billing"
prefix = "billing"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssociateContract = Action("AssociateContract")
AssociateSourceViews = Action("AssociateSourceViews")
CancelContractualInvestmentAttestation = Action(
    "CancelContractualInvestmentAttestation"
)
CreateBillingView = Action("CreateBillingView")
CreateContractualInvestmentAttestation = Action(
    "CreateContractualInvestmentAttestation"
)
DeleteBillingView = Action("DeleteBillingView")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DisassociateContract = Action("DisassociateContract")
DisassociateSourceViews = Action("DisassociateSourceViews")
GetBillingData = Action("GetBillingData")
GetBillingDetails = Action("GetBillingDetails")
GetBillingNotifications = Action("GetBillingNotifications")
GetBillingPreferences = Action("GetBillingPreferences")
GetBillingView = Action("GetBillingView")
GetBillingViewData = Action("GetBillingViewData")
GetContractInformation = Action("GetContractInformation")
GetCreditAllocationHistory = Action("GetCreditAllocationHistory")
GetCredits = Action("GetCredits")
GetCumulativeTracking = Action("GetCumulativeTracking")
GetEnterpriseSupportChargeSummary = Action("GetEnterpriseSupportChargeSummary")
GetEnterpriseSupportContractDetails = Action("GetEnterpriseSupportContractDetails")
GetForecastTracking = Action("GetForecastTracking")
GetIAMAccessPreference = Action("GetIAMAccessPreference")
GetMonthlyTracking = Action("GetMonthlyTracking")
GetPayerTracking = Action("GetPayerTracking")
GetResourcePolicy = Action("GetResourcePolicy")
GetSellerOfRecord = Action("GetSellerOfRecord")
ListAccountContractMappings = Action("ListAccountContractMappings")
ListBillingViewSegments = Action("ListBillingViewSegments")
ListBillingViews = Action("ListBillingViews")
ListBusinessSupportAccountCharges = Action("ListBusinessSupportAccountCharges")
ListBusinessSupportSubscriptionHistory = Action(
    "ListBusinessSupportSubscriptionHistory"
)
ListContractClins = Action("ListContractClins")
ListContracts = Action("ListContracts")
ListContractualInvestmentAttestations = Action("ListContractualInvestmentAttestations")
ListContractualInvestmentSummaries = Action("ListContractualInvestmentSummaries")
ListContractualInvestments = Action("ListContractualInvestments")
ListCreditEntitlementPeriods = Action("ListCreditEntitlementPeriods")
ListCreditEntitlements = Action("ListCreditEntitlements")
ListEnterpriseSupportLinkedAccountCharges = Action(
    "ListEnterpriseSupportLinkedAccountCharges"
)
ListSourceViewsForBillingView = Action("ListSourceViewsForBillingView")
ListTagsForResource = Action("ListTagsForResource")
PutContractInformation = Action("PutContractInformation")
PutResourcePolicy = Action("PutResourcePolicy")
RedeemCredits = Action("RedeemCredits")
SplitCredit = Action("SplitCredit")
TagResource = Action("TagResource")
TransferCredit = Action("TransferCredit")
UntagResource = Action("UntagResource")
UpdateBillingPreferences = Action("UpdateBillingPreferences")
UpdateBillingView = Action("UpdateBillingView")
UpdateIAMAccessPreference = Action("UpdateIAMAccessPreference")
UseSourceView = Action("UseSourceView")
