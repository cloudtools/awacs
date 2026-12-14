# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Context"
prefix = "context"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcceptCurationProposal = Action("AcceptCurationProposal")
AgenticRetrieve = Action("AgenticRetrieve")
AgenticRetrieveStream = Action("AgenticRetrieveStream")
AllowVendedLogDeliveryForResource = Action("AllowVendedLogDeliveryForResource")
AssociateCurationPolicy = Action("AssociateCurationPolicy")
CancelOntologyInduction = Action("CancelOntologyInduction")
CancelTask = Action("CancelTask")
CreateAgentContext = Action("CreateAgentContext")
CreateChangeSet = Action("CreateChangeSet")
CreateConnection = Action("CreateConnection")
CreateCurationPolicy = Action("CreateCurationPolicy")
CreateCurationPolicyVersion = Action("CreateCurationPolicyVersion")
CreateOntology = Action("CreateOntology")
DeleteAgentContext = Action("DeleteAgentContext")
DeleteConnection = Action("DeleteConnection")
DeleteCurationPolicy = Action("DeleteCurationPolicy")
DeleteEvaluation = Action("DeleteEvaluation")
DeleteOntology = Action("DeleteOntology")
DeleteOntologyInduction = Action("DeleteOntologyInduction")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DisassociateCurationPolicy = Action("DisassociateCurationPolicy")
ExecuteSql = Action("ExecuteSql")
GetAgentContext = Action("GetAgentContext")
GetAgentContextData = Action("GetAgentContextData")
GetAgentContextGraph = Action("GetAgentContextGraph")
GetAgentContextStatistics = Action("GetAgentContextStatistics")
GetAgentContextTraceStatistics = Action("GetAgentContextTraceStatistics")
GetChangeSet = Action("GetChangeSet")
GetConnection = Action("GetConnection")
GetCurationPolicy = Action("GetCurationPolicy")
GetCurationProposal = Action("GetCurationProposal")
GetEvaluation = Action("GetEvaluation")
GetOntology = Action("GetOntology")
GetOntologyInduction = Action("GetOntologyInduction")
GetResourcePolicy = Action("GetResourcePolicy")
GetSampleAgentContextJob = Action("GetSampleAgentContextJob")
GetTask = Action("GetTask")
IngestAgentContext = Action("IngestAgentContext")
ListAgentContexts = Action("ListAgentContexts")
ListChangeSetOperations = Action("ListChangeSetOperations")
ListChangeSets = Action("ListChangeSets")
ListConnections = Action("ListConnections")
ListCurationPolicies = Action("ListCurationPolicies")
ListCurationProposals = Action("ListCurationProposals")
ListEvaluations = Action("ListEvaluations")
ListOntologies = Action("ListOntologies")
ListOntologyInductions = Action("ListOntologyInductions")
ListTagsForResource = Action("ListTagsForResource")
ListTasks = Action("ListTasks")
PassConnection = Action("PassConnection")
PutResourcePolicy = Action("PutResourcePolicy")
PutTrace = Action("PutTrace")
RejectCurationProposal = Action("RejectCurationProposal")
SearchAgentContext = Action("SearchAgentContext")
StartEvaluation = Action("StartEvaluation")
StartOntologyInduction = Action("StartOntologyInduction")
StartSampleAgentContextJob = Action("StartSampleAgentContextJob")
StartTask = Action("StartTask")
TagResource = Action("TagResource")
TraverseAgentContext = Action("TraverseAgentContext")
UntagResource = Action("UntagResource")
UpdateAgentContext = Action("UpdateAgentContext")
UpdateChangeSet = Action("UpdateChangeSet")
UpdateConnection = Action("UpdateConnection")
UpdateCurationPolicy = Action("UpdateCurationPolicy")
UpdateOntology = Action("UpdateOntology")
