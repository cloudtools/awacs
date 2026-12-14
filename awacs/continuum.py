# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Continuum"
prefix = "continuum"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssociateCollector = Action("AssociateCollector")
BatchDeletePentests = Action("BatchDeletePentests")
BatchGetPentestFindings = Action("BatchGetPentestFindings")
BatchGetPentestJobContentMetadata = Action("BatchGetPentestJobContentMetadata")
BatchGetPentestJobTasks = Action("BatchGetPentestJobTasks")
BatchGetPentestJobs = Action("BatchGetPentestJobs")
BatchGetPentestLoginValidationRuns = Action("BatchGetPentestLoginValidationRuns")
BatchGetPentestThreatModelRuns = Action("BatchGetPentestThreatModelRuns")
BatchGetPentestThreats = Action("BatchGetPentestThreats")
BatchGetPentests = Action("BatchGetPentests")
BatchGetTargetDomains = Action("BatchGetTargetDomains")
CreateCodeFinding = Action("CreateCodeFinding")
CreateCodeScan = Action("CreateCodeScan")
CreateCollector = Action("CreateCollector")
CreateEnvironment = Action("CreateEnvironment")
CreateIntegration = Action("CreateIntegration")
CreatePackageDecision = Action("CreatePackageDecision")
CreatePentest = Action("CreatePentest")
CreateSupplyChainPolicy = Action("CreateSupplyChainPolicy")
CreateSupplyChainPolicyException = Action("CreateSupplyChainPolicyException")
CreateTargetDomain = Action("CreateTargetDomain")
DeleteCollector = Action("DeleteCollector")
DeleteEnvironment = Action("DeleteEnvironment")
DeleteIntegration = Action("DeleteIntegration")
DeleteSupplyChainPolicy = Action("DeleteSupplyChainPolicy")
DeleteSupplyChainPolicyException = Action("DeleteSupplyChainPolicyException")
DeleteTargetDomain = Action("DeleteTargetDomain")
DisassociateCollector = Action("DisassociateCollector")
GetCodeFinding = Action("GetCodeFinding")
GetCodeIssue = Action("GetCodeIssue")
GetCodeIssueArtifact = Action("GetCodeIssueArtifact")
GetCodeScan = Action("GetCodeScan")
GetCollector = Action("GetCollector")
GetCollectorDataAccessAuthorization = Action("GetCollectorDataAccessAuthorization")
GetEnvironment = Action("GetEnvironment")
GetIntegration = Action("GetIntegration")
GetPackageDecision = Action("GetPackageDecision")
GetResourcePolicy = Action("GetResourcePolicy")
GetSupplyChainManagedPolicy = Action("GetSupplyChainManagedPolicy")
GetSupplyChainPolicy = Action("GetSupplyChainPolicy")
GetSupplyChainPolicyException = Action("GetSupplyChainPolicyException")
GetVulnerability = Action("GetVulnerability")
ListAssociatedCollectors = Action("ListAssociatedCollectors")
ListAssociatedEnvironments = Action("ListAssociatedEnvironments")
ListCodeFindings = Action("ListCodeFindings")
ListCodeIssueArtifacts = Action("ListCodeIssueArtifacts")
ListCodeIssues = Action("ListCodeIssues")
ListCodeScans = Action("ListCodeScans")
ListCollectors = Action("ListCollectors")
ListDecisionEvidence = Action("ListDecisionEvidence")
ListEnvironments = Action("ListEnvironments")
ListIntegrations = Action("ListIntegrations")
ListPackageDecisions = Action("ListPackageDecisions")
ListPentestActorMessages = Action("ListPentestActorMessages")
ListPentestDiscoveredDomains = Action("ListPentestDiscoveredDomains")
ListPentestDiscoveredEndpoints = Action("ListPentestDiscoveredEndpoints")
ListPentestFindings = Action("ListPentestFindings")
ListPentestIntegratedResources = Action("ListPentestIntegratedResources")
ListPentestJobTasks = Action("ListPentestJobTasks")
ListPentestJobs = Action("ListPentestJobs")
ListPentestResourcesFromIntegration = Action("ListPentestResourcesFromIntegration")
ListPentestThreatModelRuns = Action("ListPentestThreatModelRuns")
ListPentestThreats = Action("ListPentestThreats")
ListPentests = Action("ListPentests")
ListSupplyChainPolicies = Action("ListSupplyChainPolicies")
ListSupplyChainPolicyExceptions = Action("ListSupplyChainPolicyExceptions")
ListTagsForResource = Action("ListTagsForResource")
ListTargetDomains = Action("ListTargetDomains")
PutResourcePolicy = Action("PutResourcePolicy")
StartIntegrationAuthorization = Action("StartIntegrationAuthorization")
StartPentestCodeRemediation = Action("StartPentestCodeRemediation")
StartPentestJob = Action("StartPentestJob")
StartPentestLoginValidationRun = Action("StartPentestLoginValidationRun")
StartPentestThreatModelRun = Action("StartPentestThreatModelRun")
StopPentestJob = Action("StopPentestJob")
StopPentestThreatModelRun = Action("StopPentestThreatModelRun")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateCollector = Action("UpdateCollector")
UpdateEnvironment = Action("UpdateEnvironment")
UpdateIntegration = Action("UpdateIntegration")
UpdatePentest = Action("UpdatePentest")
UpdatePentestDiscoveredDomains = Action("UpdatePentestDiscoveredDomains")
UpdatePentestFinding = Action("UpdatePentestFinding")
UpdatePentestIntegratedResources = Action("UpdatePentestIntegratedResources")
UpdateSupplyChainPolicy = Action("UpdateSupplyChainPolicy")
UpdateSupplyChainPolicyException = Action("UpdateSupplyChainPolicyException")
UpdateTargetDomain = Action("UpdateTargetDomain")
VerifyTargetDomain = Action("VerifyTargetDomain")
