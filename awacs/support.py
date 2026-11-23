# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Support"
prefix = "support"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AddAttachmentsToSet = Action("AddAttachmentsToSet")
AddCommunicationToCase = Action("AddCommunicationToCase")
AddRelatedItemToCase = Action("AddRelatedItemToCase")
CreateCase = Action("CreateCase")
DescribeAttachment = Action("DescribeAttachment")
DescribeCaseAttributes = Action("DescribeCaseAttributes")
DescribeCaseOptions = Action("DescribeCaseOptions")
DescribeCases = Action("DescribeCases")
DescribeCommunication = Action("DescribeCommunication")
DescribeCommunications = Action("DescribeCommunications")
DescribeCreateCaseOptions = Action("DescribeCreateCaseOptions")
DescribeIssueTypes = Action("DescribeIssueTypes")
DescribeRelatedItems = Action("DescribeRelatedItems")
DescribeServices = Action("DescribeServices")
DescribeSeverityLevels = Action("DescribeSeverityLevels")
DescribeSupportLevel = Action("DescribeSupportLevel")
DescribeSupportedLanguages = Action("DescribeSupportedLanguages")
DescribeTrustedAdvisorCheckRefreshStatuses = Action(
    "DescribeTrustedAdvisorCheckRefreshStatuses"
)
DescribeTrustedAdvisorCheckResult = Action("DescribeTrustedAdvisorCheckResult")
DescribeTrustedAdvisorCheckSummaries = Action("DescribeTrustedAdvisorCheckSummaries")
DescribeTrustedAdvisorChecks = Action("DescribeTrustedAdvisorChecks")
DisconnectLiveContactForCase = Action("DisconnectLiveContactForCase")
DownloadAttachment = Action("DownloadAttachment")
GetInteraction = Action("GetInteraction")
InitiateCallForCase = Action("InitiateCallForCase")
InitiateChatForCase = Action("InitiateChatForCase")
InitiateLiveContactForCase = Action("InitiateLiveContactForCase")
ListInteractionEntries = Action("ListInteractionEntries")
ListInteractions = Action("ListInteractions")
PutCaseAttributes = Action("PutCaseAttributes")
RateCaseCommunication = Action("RateCaseCommunication")
RefreshTrustedAdvisorCheck = Action("RefreshTrustedAdvisorCheck")
ResolveCase = Action("ResolveCase")
ResolveInteraction = Action("ResolveInteraction")
SearchForCases = Action("SearchForCases")
SearchInteractions = Action("SearchInteractions")
StartInteraction = Action("StartInteraction")
UpdateCaseSeverity = Action("UpdateCaseSeverity")
UpdateInteraction = Action("UpdateInteraction")
UploadAttachment = Action("UploadAttachment")
