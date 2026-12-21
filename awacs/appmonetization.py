# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS App Monetization"
prefix = "appmonetization"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AllowVendedLogDeliveryForResource = Action("AllowVendedLogDeliveryForResource")
ArchiveMetric = Action("ArchiveMetric")
ArchivePlan = Action("ArchivePlan")
CancelSubscription = Action("CancelSubscription")
CreateApp = Action("CreateApp")
CreateAppPaymentRegistration = Action("CreateAppPaymentRegistration")
CreateBillingPortalSession = Action("CreateBillingPortalSession")
CreateMetric = Action("CreateMetric")
CreateOneTimeCheckoutSession = Action("CreateOneTimeCheckoutSession")
CreateOneTimePrice = Action("CreateOneTimePrice")
CreatePlan = Action("CreatePlan")
CreateSubscriptionCheckoutSession = Action("CreateSubscriptionCheckoutSession")
DeleteApp = Action("DeleteApp")
DeleteOneTimePrice = Action("DeleteOneTimePrice")
DeleteThirdPartyCost = Action("DeleteThirdPartyCost")
GetApp = Action("GetApp")
GetAppInfraCostSummary = Action("GetAppInfraCostSummary")
GetAppPaymentRegistration = Action("GetAppPaymentRegistration")
GetAppRevenueSummary = Action("GetAppRevenueSummary")
GetAppSubscriptionSummary = Action("GetAppSubscriptionSummary")
GetAppUsageSummary = Action("GetAppUsageSummary")
GetEntitlementDecision = Action("GetEntitlementDecision")
GetMetric = Action("GetMetric")
GetMetricUsage = Action("GetMetricUsage")
GetOneTimePrice = Action("GetOneTimePrice")
GetPlan = Action("GetPlan")
GetPlanRecommendation = Action("GetPlanRecommendation")
GetSubscription = Action("GetSubscription")
GetSubscriptionHistory = Action("GetSubscriptionHistory")
GetThirdPartyCost = Action("GetThirdPartyCost")
ListApps = Action("ListApps")
ListMetrics = Action("ListMetrics")
ListOneTimePrices = Action("ListOneTimePrices")
ListPlans = Action("ListPlans")
ListSubscriptions = Action("ListSubscriptions")
ListTagsForResource = Action("ListTagsForResource")
ListThirdPartyCosts = Action("ListThirdPartyCosts")
PublishDraft = Action("PublishDraft")
PutAwsServiceEvent = Action("PutAwsServiceEvent")
PutCustomCharges = Action("PutCustomCharges")
PutEvent = Action("PutEvent")
PutThirdPartyCost = Action("PutThirdPartyCost")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateApp = Action("UpdateApp")
UpdateAppPaymentRegistration = Action("UpdateAppPaymentRegistration")
UpdateMetric = Action("UpdateMetric")
UpdateOneTimePrice = Action("UpdateOneTimePrice")
UpdatePlan = Action("UpdatePlan")
