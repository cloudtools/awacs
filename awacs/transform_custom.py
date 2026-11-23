# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Transform custom"
prefix = "transform-custom"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


BatchCreateFindings = Action("BatchCreateFindings")
BatchUpdateFindings = Action("BatchUpdateFindings")
CancelSkillCreationJob = Action("CancelSkillCreationJob")
CompleteTransformationPackageUpload = Action("CompleteTransformationPackageUpload")
ConnectSource = Action("ConnectSource")
ContributeKnowledgeItems = Action("ContributeKnowledgeItems")
ConverseStream = Action("ConverseStream")
CreateAnalysis = Action("CreateAnalysis")
CreateCampaign = Action("CreateCampaign")
CreateRemediation = Action("CreateRemediation")
CreateRemediationPlan = Action("CreateRemediationPlan")
CreateRepository = Action("CreateRepository")
CreateSource = Action("CreateSource")
CreateTransformationPackageUrl = Action("CreateTransformationPackageUrl")
DeleteAnalysis = Action("DeleteAnalysis")
DeleteCampaign = Action("DeleteCampaign")
DeleteFinding = Action("DeleteFinding")
DeleteKnowledgeItem = Action("DeleteKnowledgeItem")
DeleteRemediation = Action("DeleteRemediation")
DeleteRemediationPlan = Action("DeleteRemediationPlan")
DeleteRepository = Action("DeleteRepository")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DeleteSource = Action("DeleteSource")
DeleteTransformationPackage = Action("DeleteTransformationPackage")
ExecuteTransformation = Action("ExecuteTransformation")
GetAnalysis = Action("GetAnalysis")
GetAnalysisArtifactDownloadUrl = Action("GetAnalysisArtifactDownloadUrl")
GetCampaign = Action("GetCampaign")
GetFinding = Action("GetFinding")
GetFindingGroups = Action("GetFindingGroups")
GetIssueGroup = Action("GetIssueGroup")
GetKnowledgeItem = Action("GetKnowledgeItem")
GetRemediation = Action("GetRemediation")
GetRemediationPlan = Action("GetRemediationPlan")
GetRepository = Action("GetRepository")
GetResourcePolicy = Action("GetResourcePolicy")
GetSkillCreationJob = Action("GetSkillCreationJob")
GetSource = Action("GetSource")
GetTransformationPackageUrl = Action("GetTransformationPackageUrl")
ListAnalyses = Action("ListAnalyses")
ListAnalysisArtifacts = Action("ListAnalysisArtifacts")
ListCampaignRepositories = Action("ListCampaignRepositories")
ListCampaigns = Action("ListCampaigns")
ListFindings = Action("ListFindings")
ListIssueGroups = Action("ListIssueGroups")
ListKnowledgeItems = Action("ListKnowledgeItems")
ListRemediationPlans = Action("ListRemediationPlans")
ListRemediations = Action("ListRemediations")
ListRepositories = Action("ListRepositories")
ListSkillCreationJobs = Action("ListSkillCreationJobs")
ListSources = Action("ListSources")
ListTagsForResource = Action("ListTagsForResource")
ListTransformationPackageMetadata = Action("ListTransformationPackageMetadata")
ListTransformationPackageShares = Action("ListTransformationPackageShares")
PutResourcePolicy = Action("PutResourcePolicy")
ReadRepositoryContent = Action("ReadRepositoryContent")
SendTelemetryEvent = Action("SendTelemetryEvent")
ShareTransformationPackage = Action("ShareTransformationPackage")
StartSkillCreationJob = Action("StartSkillCreationJob")
TagResource = Action("TagResource")
UnshareTransformationPackage = Action("UnshareTransformationPackage")
UntagResource = Action("UntagResource")
UpdateAnalysis = Action("UpdateAnalysis")
UpdateCampaign = Action("UpdateCampaign")
UpdateCampaignRepositoryStatus = Action("UpdateCampaignRepositoryStatus")
UpdateIssueGroup = Action("UpdateIssueGroup")
UpdateKnowledgeItemConfiguration = Action("UpdateKnowledgeItemConfiguration")
UpdateKnowledgeItemStatus = Action("UpdateKnowledgeItemStatus")
UpdateRemediation = Action("UpdateRemediation")
UpdateRemediationPlan = Action("UpdateRemediationPlan")
UpdateRepository = Action("UpdateRepository")
UpdateSkillCreationJob = Action("UpdateSkillCreationJob")
UpdateSource = Action("UpdateSource")
WriteRepositoryContent = Action("WriteRepositoryContent")
