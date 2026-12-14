# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Bedrock"
prefix = "bedrock"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AgenticRetrieveStream = Action("AgenticRetrieveStream")
AllowVendedLogDeliveryForResource = Action("AllowVendedLogDeliveryForResource")
ApplyGuardrail = Action("ApplyGuardrail")
ArchiveAnthropicAgent = Action("ArchiveAnthropicAgent")
ArchiveAnthropicMemoryStore = Action("ArchiveAnthropicMemoryStore")
ArchiveAnthropicSession = Action("ArchiveAnthropicSession")
ArchiveAnthropicSessionThread = Action("ArchiveAnthropicSessionThread")
ArchiveProject = Action("ArchiveProject")
AssociateAgentCollaborator = Action("AssociateAgentCollaborator")
AssociateAgentKnowledgeBase = Action("AssociateAgentKnowledgeBase")
AssociateThirdPartyKnowledgeBase = Action("AssociateThirdPartyKnowledgeBase")
BatchDeleteAdvancedPromptOptimizationJob = Action(
    "BatchDeleteAdvancedPromptOptimizationJob"
)
BatchDeleteEvaluationJob = Action("BatchDeleteEvaluationJob")
CallWithBearerToken = Action("CallWithBearerToken")
CancelAutomatedReasoningPolicyBuildWorkflow = Action(
    "CancelAutomatedReasoningPolicyBuildWorkflow"
)
CancelInvoke = Action("CancelInvoke")
CheckIngestedDocumentAcl = Action("CheckIngestedDocumentAcl")
CopyBlueprintStage = Action("CopyBlueprintStage")
CountTokens = Action("CountTokens")
CreateAdvancedPromptOptimizationJob = Action("CreateAdvancedPromptOptimizationJob")
CreateAgent = Action("CreateAgent")
CreateAgentActionGroup = Action("CreateAgentActionGroup")
CreateAgentAlias = Action("CreateAgentAlias")
CreateAgentDraftSnapshot = Action("CreateAgentDraftSnapshot")
CreateAnthropicAgent = Action("CreateAnthropicAgent")
CreateAnthropicMemory = Action("CreateAnthropicMemory")
CreateAnthropicMemoryStore = Action("CreateAnthropicMemoryStore")
CreateAnthropicSession = Action("CreateAnthropicSession")
CreateAnthropicSessionAttachment = Action("CreateAnthropicSessionAttachment")
CreateAnthropicSessionConnection = Action("CreateAnthropicSessionConnection")
CreateAutomatedReasoningPolicy = Action("CreateAutomatedReasoningPolicy")
CreateAutomatedReasoningPolicyTestCase = Action(
    "CreateAutomatedReasoningPolicyTestCase"
)
CreateAutomatedReasoningPolicyVersion = Action("CreateAutomatedReasoningPolicyVersion")
CreateBlueprint = Action("CreateBlueprint")
CreateBlueprintVersion = Action("CreateBlueprintVersion")
CreateCustomModel = Action("CreateCustomModel")
CreateCustomModelDeployment = Action("CreateCustomModelDeployment")
CreateDataAutomationLibrary = Action("CreateDataAutomationLibrary")
CreateDataAutomationProject = Action("CreateDataAutomationProject")
CreateDataSource = Action("CreateDataSource")
CreateDataSourceToken = Action("CreateDataSourceToken")
CreateEvaluationJob = Action("CreateEvaluationJob")
CreateFlow = Action("CreateFlow")
CreateFlowAlias = Action("CreateFlowAlias")
CreateFlowVersion = Action("CreateFlowVersion")
CreateFoundationModelAgreement = Action("CreateFoundationModelAgreement")
CreateGuardrail = Action("CreateGuardrail")
CreateGuardrailVersion = Action("CreateGuardrailVersion")
CreateInferenceProfile = Action("CreateInferenceProfile")
CreateInvocation = Action("CreateInvocation")
CreateKnowledgeBase = Action("CreateKnowledgeBase")
CreateMarketplaceModelEndpoint = Action("CreateMarketplaceModelEndpoint")
CreateModelCopyJob = Action("CreateModelCopyJob")
CreateModelCustomizationJob = Action("CreateModelCustomizationJob")
CreateModelEvaluationJob = Action("CreateModelEvaluationJob")
CreateModelImportJob = Action("CreateModelImportJob")
CreateModelInvocationJob = Action("CreateModelInvocationJob")
CreateProject = Action("CreateProject")
CreatePrompt = Action("CreatePrompt")
CreatePromptRouter = Action("CreatePromptRouter")
CreatePromptVersion = Action("CreatePromptVersion")
CreateProvisionedModelThroughput = Action("CreateProvisionedModelThroughput")
CreateRetrievalInstruction = Action("CreateRetrievalInstruction")
CreateRetrievalInstructionVersion = Action("CreateRetrievalInstructionVersion")
CreateSession = Action("CreateSession")
CreateSmartRouter = Action("CreateSmartRouter")
DeleteAccountDataRetentionStorage = Action("DeleteAccountDataRetentionStorage")
DeleteAgent = Action("DeleteAgent")
DeleteAgentActionGroup = Action("DeleteAgentActionGroup")
DeleteAgentAlias = Action("DeleteAgentAlias")
DeleteAgentMemory = Action("DeleteAgentMemory")
DeleteAgentVersion = Action("DeleteAgentVersion")
DeleteAnthropicMemory = Action("DeleteAnthropicMemory")
DeleteAnthropicMemoryStore = Action("DeleteAnthropicMemoryStore")
DeleteAnthropicSession = Action("DeleteAnthropicSession")
DeleteAutomatedReasoningPolicy = Action("DeleteAutomatedReasoningPolicy")
DeleteAutomatedReasoningPolicyBuildWorkflow = Action(
    "DeleteAutomatedReasoningPolicyBuildWorkflow"
)
DeleteAutomatedReasoningPolicyTestCase = Action(
    "DeleteAutomatedReasoningPolicyTestCase"
)
DeleteBlueprint = Action("DeleteBlueprint")
DeleteCustomModel = Action("DeleteCustomModel")
DeleteCustomModelDeployment = Action("DeleteCustomModelDeployment")
DeleteDataAutomationLibrary = Action("DeleteDataAutomationLibrary")
DeleteDataAutomationProject = Action("DeleteDataAutomationProject")
DeleteDataSource = Action("DeleteDataSource")
DeleteEnforcedGuardrailConfiguration = Action("DeleteEnforcedGuardrailConfiguration")
DeleteFlow = Action("DeleteFlow")
DeleteFlowAlias = Action("DeleteFlowAlias")
DeleteFlowVersion = Action("DeleteFlowVersion")
DeleteFoundationModelAgreement = Action("DeleteFoundationModelAgreement")
DeleteGuardrail = Action("DeleteGuardrail")
DeleteImportedModel = Action("DeleteImportedModel")
DeleteInferenceProfile = Action("DeleteInferenceProfile")
DeleteInvoke = Action("DeleteInvoke")
DeleteKnowledgeBase = Action("DeleteKnowledgeBase")
DeleteKnowledgeBaseDocuments = Action("DeleteKnowledgeBaseDocuments")
DeleteMarketplaceModelAgreement = Action("DeleteMarketplaceModelAgreement")
DeleteMarketplaceModelEndpoint = Action("DeleteMarketplaceModelEndpoint")
DeleteModelInvocationLoggingConfiguration = Action(
    "DeleteModelInvocationLoggingConfiguration"
)
DeleteOrganizationDataRetentionStorage = Action(
    "DeleteOrganizationDataRetentionStorage"
)
DeleteProjectDataRetentionStorage = Action("DeleteProjectDataRetentionStorage")
DeletePrompt = Action("DeletePrompt")
DeletePromptRouter = Action("DeletePromptRouter")
DeleteProvisionedModelThroughput = Action("DeleteProvisionedModelThroughput")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DeleteRetrievalInstruction = Action("DeleteRetrievalInstruction")
DeleteSession = Action("DeleteSession")
DeleteSmartRouter = Action("DeleteSmartRouter")
DeregisterMarketplaceModelEndpoint = Action("DeregisterMarketplaceModelEndpoint")
DetectGeneratedContent = Action("DetectGeneratedContent")
DisassociateAgentCollaborator = Action("DisassociateAgentCollaborator")
DisassociateAgentKnowledgeBase = Action("DisassociateAgentKnowledgeBase")
EndSession = Action("EndSession")
ExportAutomatedReasoningPolicyVersion = Action("ExportAutomatedReasoningPolicyVersion")
GenerateQuery = Action("GenerateQuery")
GetAccountDataRetention = Action("GetAccountDataRetention")
GetAccountDataRetentionStorage = Action("GetAccountDataRetentionStorage")
GetAdvancedPromptOptimizationJob = Action("GetAdvancedPromptOptimizationJob")
GetAgent = Action("GetAgent")
GetAgentActionGroup = Action("GetAgentActionGroup")
GetAgentAlias = Action("GetAgentAlias")
GetAgentCollaborator = Action("GetAgentCollaborator")
GetAgentKnowledgeBase = Action("GetAgentKnowledgeBase")
GetAgentMemory = Action("GetAgentMemory")
GetAgentVersion = Action("GetAgentVersion")
GetAnthropicAgent = Action("GetAnthropicAgent")
GetAnthropicEncryptionConfiguration = Action("GetAnthropicEncryptionConfiguration")
GetAnthropicMemories = Action("GetAnthropicMemories")
GetAnthropicMemory = Action("GetAnthropicMemory")
GetAnthropicMemoryStore = Action("GetAnthropicMemoryStore")
GetAnthropicMemoryVersion = Action("GetAnthropicMemoryVersion")
GetAnthropicMemoryVersions = Action("GetAnthropicMemoryVersions")
GetAnthropicSession = Action("GetAnthropicSession")
GetAnthropicSessionEvents = Action("GetAnthropicSessionEvents")
GetAnthropicSessionEventsWithResponseStream = Action(
    "GetAnthropicSessionEventsWithResponseStream"
)
GetAnthropicSessionThread = Action("GetAnthropicSessionThread")
GetAnthropicSessionThreadEvents = Action("GetAnthropicSessionThreadEvents")
GetAnthropicSessionThreadEventsWithResponseStream = Action(
    "GetAnthropicSessionThreadEventsWithResponseStream"
)
GetAnthropicSessionThreads = Action("GetAnthropicSessionThreads")
GetAsyncInvoke = Action("GetAsyncInvoke")
GetAutomatedReasoningPolicy = Action("GetAutomatedReasoningPolicy")
GetAutomatedReasoningPolicyAnnotations = Action(
    "GetAutomatedReasoningPolicyAnnotations"
)
GetAutomatedReasoningPolicyBuildWorkflow = Action(
    "GetAutomatedReasoningPolicyBuildWorkflow"
)
GetAutomatedReasoningPolicyBuildWorkflowResultAssets = Action(
    "GetAutomatedReasoningPolicyBuildWorkflowResultAssets"
)
GetAutomatedReasoningPolicyNextScenario = Action(
    "GetAutomatedReasoningPolicyNextScenario"
)
GetAutomatedReasoningPolicyTestCase = Action("GetAutomatedReasoningPolicyTestCase")
GetAutomatedReasoningPolicyTestResult = Action("GetAutomatedReasoningPolicyTestResult")
GetBlueprint = Action("GetBlueprint")
GetBlueprintOptimizationStatus = Action("GetBlueprintOptimizationStatus")
GetBlueprintRecommendation = Action("GetBlueprintRecommendation")
GetCustomModel = Action("GetCustomModel")
GetCustomModelDeployment = Action("GetCustomModelDeployment")
GetDataAutomationLibrary = Action("GetDataAutomationLibrary")
GetDataAutomationLibraryEntity = Action("GetDataAutomationLibraryEntity")
GetDataAutomationLibraryIngestionJob = Action("GetDataAutomationLibraryIngestionJob")
GetDataAutomationProject = Action("GetDataAutomationProject")
GetDataAutomationStatus = Action("GetDataAutomationStatus")
GetDataSource = Action("GetDataSource")
GetDataSourceAuthorizationUrl = Action("GetDataSourceAuthorizationUrl")
GetDocumentContent = Action("GetDocumentContent")
GetEvaluationJob = Action("GetEvaluationJob")
GetExecutionFlowSnapshot = Action("GetExecutionFlowSnapshot")
GetFlow = Action("GetFlow")
GetFlowAlias = Action("GetFlowAlias")
GetFlowExecution = Action("GetFlowExecution")
GetFlowVersion = Action("GetFlowVersion")
GetFoundationModel = Action("GetFoundationModel")
GetFoundationModelAvailability = Action("GetFoundationModelAvailability")
GetGuardrail = Action("GetGuardrail")
GetImportedModel = Action("GetImportedModel")
GetInferenceProfile = Action("GetInferenceProfile")
GetIngestedDocumentAcl = Action("GetIngestedDocumentAcl")
GetIngestionJob = Action("GetIngestionJob")
GetInvocationStep = Action("GetInvocationStep")
GetInvoke = Action("GetInvoke")
GetKnowledgeBase = Action("GetKnowledgeBase")
GetKnowledgeBaseDocuments = Action("GetKnowledgeBaseDocuments")
GetMarketplaceModelEndpoint = Action("GetMarketplaceModelEndpoint")
GetModelCopyJob = Action("GetModelCopyJob")
GetModelCustomizationJob = Action("GetModelCustomizationJob")
GetModelEvaluationJob = Action("GetModelEvaluationJob")
GetModelImportJob = Action("GetModelImportJob")
GetModelInvocationJob = Action("GetModelInvocationJob")
GetModelInvocationLoggingConfiguration = Action(
    "GetModelInvocationLoggingConfiguration"
)
GetOrganizationDataRetentionStorage = Action("GetOrganizationDataRetentionStorage")
GetProject = Action("GetProject")
GetProjectDataRetentionStorage = Action("GetProjectDataRetentionStorage")
GetPrompt = Action("GetPrompt")
GetPromptRouter = Action("GetPromptRouter")
GetProvisionedModelThroughput = Action("GetProvisionedModelThroughput")
GetResourcePolicy = Action("GetResourcePolicy")
GetRetrievalInstruction = Action("GetRetrievalInstruction")
GetSession = Action("GetSession")
GetSmartRouter = Action("GetSmartRouter")
GetTrustedAccessProgram = Action("GetTrustedAccessProgram")
GetTrustedAccessProgramAccountEnrollment = Action(
    "GetTrustedAccessProgramAccountEnrollment"
)
GetTrustedAccessProgramOrganizationEnrollment = Action(
    "GetTrustedAccessProgramOrganizationEnrollment"
)
GetTrustedAccessProgramProjectEnrollment = Action(
    "GetTrustedAccessProgramProjectEnrollment"
)
GetUseCaseForModelAccess = Action("GetUseCaseForModelAccess")
IngestKnowledgeBaseDocuments = Action("IngestKnowledgeBaseDocuments")
InvokeAgent = Action("InvokeAgent")
InvokeAutomatedReasoningPolicy = Action("InvokeAutomatedReasoningPolicy")
InvokeBlueprintOptimizationAsync = Action("InvokeBlueprintOptimizationAsync")
InvokeBlueprintRecommendationAsync = Action("InvokeBlueprintRecommendationAsync")
InvokeBuilder = Action("InvokeBuilder")
InvokeDataAutomation = Action("InvokeDataAutomation")
InvokeDataAutomationAsync = Action("InvokeDataAutomationAsync")
InvokeDataAutomationLibraryIngestionJob = Action(
    "InvokeDataAutomationLibraryIngestionJob"
)
InvokeFlow = Action("InvokeFlow")
InvokeGuardrailChecks = Action("InvokeGuardrailChecks")
InvokeInlineAgent = Action("InvokeInlineAgent")
InvokeModel = Action("InvokeModel")
InvokeModelWithResponseStream = Action("InvokeModelWithResponseStream")
InvokeTool = Action("InvokeTool")
ListAdvancedPromptOptimizationJobs = Action("ListAdvancedPromptOptimizationJobs")
ListAgentActionGroups = Action("ListAgentActionGroups")
ListAgentAliases = Action("ListAgentAliases")
ListAgentCollaborators = Action("ListAgentCollaborators")
ListAgentKnowledgeBases = Action("ListAgentKnowledgeBases")
ListAgentVersions = Action("ListAgentVersions")
ListAgents = Action("ListAgents")
ListAnthropicAgentVersions = Action("ListAnthropicAgentVersions")
ListAnthropicAgents = Action("ListAnthropicAgents")
ListAnthropicMemoryStores = Action("ListAnthropicMemoryStores")
ListAnthropicSessions = Action("ListAnthropicSessions")
ListAsyncInvokes = Action("ListAsyncInvokes")
ListAutomatedReasoningPolicies = Action("ListAutomatedReasoningPolicies")
ListAutomatedReasoningPolicyBuildWorkflows = Action(
    "ListAutomatedReasoningPolicyBuildWorkflows"
)
ListAutomatedReasoningPolicyTestCases = Action("ListAutomatedReasoningPolicyTestCases")
ListAutomatedReasoningPolicyTestResults = Action(
    "ListAutomatedReasoningPolicyTestResults"
)
ListBlueprints = Action("ListBlueprints")
ListCustomModelDeployments = Action("ListCustomModelDeployments")
ListCustomModels = Action("ListCustomModels")
ListDataAutomationLibraries = Action("ListDataAutomationLibraries")
ListDataAutomationLibraryEntities = Action("ListDataAutomationLibraryEntities")
ListDataAutomationLibraryIngestionJobs = Action(
    "ListDataAutomationLibraryIngestionJobs"
)
ListDataAutomationProjects = Action("ListDataAutomationProjects")
ListDataSources = Action("ListDataSources")
ListEnforcedGuardrailsConfiguration = Action("ListEnforcedGuardrailsConfiguration")
ListEvaluationJobs = Action("ListEvaluationJobs")
ListFlowAliases = Action("ListFlowAliases")
ListFlowExecutionEvents = Action("ListFlowExecutionEvents")
ListFlowExecutions = Action("ListFlowExecutions")
ListFlowVersions = Action("ListFlowVersions")
ListFlows = Action("ListFlows")
ListFoundationModelAgreementOffers = Action("ListFoundationModelAgreementOffers")
ListFoundationModels = Action("ListFoundationModels")
ListGuardrails = Action("ListGuardrails")
ListImportedModels = Action("ListImportedModels")
ListInferenceProfiles = Action("ListInferenceProfiles")
ListIngestionJobs = Action("ListIngestionJobs")
ListInvocationSteps = Action("ListInvocationSteps")
ListInvocations = Action("ListInvocations")
ListKnowledgeBaseDocuments = Action("ListKnowledgeBaseDocuments")
ListKnowledgeBases = Action("ListKnowledgeBases")
ListMarketplaceModelEndpoints = Action("ListMarketplaceModelEndpoints")
ListModelCopyJobs = Action("ListModelCopyJobs")
ListModelCustomizationJobs = Action("ListModelCustomizationJobs")
ListModelEvaluationJobs = Action("ListModelEvaluationJobs")
ListModelImportJobs = Action("ListModelImportJobs")
ListModelInvocationJobs = Action("ListModelInvocationJobs")
ListProjects = Action("ListProjects")
ListPromptRouters = Action("ListPromptRouters")
ListPrompts = Action("ListPrompts")
ListProvisionedModelThroughputs = Action("ListProvisionedModelThroughputs")
ListRetrievalInstructionVersions = Action("ListRetrievalInstructionVersions")
ListRetrievalInstructions = Action("ListRetrievalInstructions")
ListSessions = Action("ListSessions")
ListSmartRouters = Action("ListSmartRouters")
ListTagsForResource = Action("ListTagsForResource")
ListTrustedAccessPrograms = Action("ListTrustedAccessPrograms")
OptimizePrompt = Action("OptimizePrompt")
PrepareAgent = Action("PrepareAgent")
PrepareFlow = Action("PrepareFlow")
PutAccountDataRetention = Action("PutAccountDataRetention")
PutAccountDataRetentionStorage = Action("PutAccountDataRetentionStorage")
PutAnthropicEncryptionConfiguration = Action("PutAnthropicEncryptionConfiguration")
PutEnforcedGuardrailConfiguration = Action("PutEnforcedGuardrailConfiguration")
PutFoundationModelEntitlement = Action("PutFoundationModelEntitlement")
PutInvocationStep = Action("PutInvocationStep")
PutModelInvocationLoggingConfiguration = Action(
    "PutModelInvocationLoggingConfiguration"
)
PutOrganizationDataRetentionStorage = Action("PutOrganizationDataRetentionStorage")
PutProjectDataRetentionStorage = Action("PutProjectDataRetentionStorage")
PutResourcePolicy = Action("PutResourcePolicy")
PutTrustedAccessProgramAccountEnrollment = Action(
    "PutTrustedAccessProgramAccountEnrollment"
)
PutTrustedAccessProgramOrganizationEnrollment = Action(
    "PutTrustedAccessProgramOrganizationEnrollment"
)
PutTrustedAccessProgramProjectEnrollment = Action(
    "PutTrustedAccessProgramProjectEnrollment"
)
PutUseCaseForModelAccess = Action("PutUseCaseForModelAccess")
QueryKnowledgeBase = Action("QueryKnowledgeBase")
RedactAnthropicMemoryVersion = Action("RedactAnthropicMemoryVersion")
RegisterMarketplaceModelEndpoint = Action("RegisterMarketplaceModelEndpoint")
RenderPrompt = Action("RenderPrompt")
Rerank = Action("Rerank")
Retrieve = Action("Retrieve")
RetrieveAndGenerate = Action("RetrieveAndGenerate")
SelectModel = Action("SelectModel")
SendAnthropicSessionEvents = Action("SendAnthropicSessionEvents")
SendKnowledgeBaseEntities = Action("SendKnowledgeBaseEntities")
StartAutomatedReasoningPolicyBuildWorkflow = Action(
    "StartAutomatedReasoningPolicyBuildWorkflow"
)
StartAutomatedReasoningPolicyTestWorkflow = Action(
    "StartAutomatedReasoningPolicyTestWorkflow"
)
StartFlowExecution = Action("StartFlowExecution")
StartIngestionJob = Action("StartIngestionJob")
StartTrustedAccessProgramAccountApplication = Action(
    "StartTrustedAccessProgramAccountApplication"
)
StartTrustedAccessProgramOrganizationApplication = Action(
    "StartTrustedAccessProgramOrganizationApplication"
)
StartTrustedAccessProgramProjectApplication = Action(
    "StartTrustedAccessProgramProjectApplication"
)
StopAdvancedPromptOptimizationJob = Action("StopAdvancedPromptOptimizationJob")
StopEvaluationJob = Action("StopEvaluationJob")
StopFlowExecution = Action("StopFlowExecution")
StopIngestionJob = Action("StopIngestionJob")
StopModelCustomizationJob = Action("StopModelCustomizationJob")
StopModelInvocationJob = Action("StopModelInvocationJob")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAgent = Action("UpdateAgent")
UpdateAgentActionGroup = Action("UpdateAgentActionGroup")
UpdateAgentAlias = Action("UpdateAgentAlias")
UpdateAgentCollaborator = Action("UpdateAgentCollaborator")
UpdateAgentKnowledgeBase = Action("UpdateAgentKnowledgeBase")
UpdateAnthropicAgent = Action("UpdateAnthropicAgent")
UpdateAnthropicMemory = Action("UpdateAnthropicMemory")
UpdateAnthropicMemoryStore = Action("UpdateAnthropicMemoryStore")
UpdateAnthropicSession = Action("UpdateAnthropicSession")
UpdateAutomatedReasoningPolicy = Action("UpdateAutomatedReasoningPolicy")
UpdateAutomatedReasoningPolicyAnnotations = Action(
    "UpdateAutomatedReasoningPolicyAnnotations"
)
UpdateAutomatedReasoningPolicyTestCase = Action(
    "UpdateAutomatedReasoningPolicyTestCase"
)
UpdateBlueprint = Action("UpdateBlueprint")
UpdateCustomModelDeployment = Action("UpdateCustomModelDeployment")
UpdateDataAutomationLibrary = Action("UpdateDataAutomationLibrary")
UpdateDataAutomationProject = Action("UpdateDataAutomationProject")
UpdateDataSource = Action("UpdateDataSource")
UpdateFlow = Action("UpdateFlow")
UpdateFlowAlias = Action("UpdateFlowAlias")
UpdateGuardrail = Action("UpdateGuardrail")
UpdateKnowledgeBase = Action("UpdateKnowledgeBase")
UpdateMarketplaceModelEndpoint = Action("UpdateMarketplaceModelEndpoint")
UpdateProject = Action("UpdateProject")
UpdatePrompt = Action("UpdatePrompt")
UpdateProvisionedModelThroughput = Action("UpdateProvisionedModelThroughput")
UpdateRetrievalInstruction = Action("UpdateRetrievalInstruction")
UpdateSession = Action("UpdateSession")
UpdateSmartRouter = Action("UpdateSmartRouter")
ValidateFlowDefinition = Action("ValidateFlowDefinition")
