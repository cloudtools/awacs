# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Connect Health"
prefix = "health-agent"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


ActivateSubscription = Action("ActivateSubscription")
BatchRefillPatientPharmacyPrescriptions = Action(
    "BatchRefillPatientPharmacyPrescriptions"
)
CancelAppointment = Action("CancelAppointment")
CreateAgent = Action("CreateAgent")
CreateDataset = Action("CreateDataset")
CreateDomain = Action("CreateDomain")
CreateIntegration = Action("CreateIntegration")
CreateSession = Action("CreateSession")
CreateSubscription = Action("CreateSubscription")
DeactivateSubscription = Action("DeactivateSubscription")
DeleteAgent = Action("DeleteAgent")
DeleteDataset = Action("DeleteDataset")
DeleteDomain = Action("DeleteDomain")
DeleteIntegration = Action("DeleteIntegration")
GetAgent = Action("GetAgent")
GetCareTeamProvider = Action("GetCareTeamProvider")
GetDataset = Action("GetDataset")
GetDomain = Action("GetDomain")
GetDomainAnalytics = Action("GetDomainAnalytics")
GetIntegration = Action("GetIntegration")
GetMedicalCodingJob = Action("GetMedicalCodingJob")
GetMedicalScribeListeningSession = Action("GetMedicalScribeListeningSession")
GetPatient = Action("GetPatient")
GetPatientInsightsJob = Action("GetPatientInsightsJob")
GetPractitioner = Action("GetPractitioner")
GetSessionContext = Action("GetSessionContext")
GetSubscription = Action("GetSubscription")
InvokeAgent = Action("InvokeAgent")
ListAgents = Action("ListAgents")
ListAppointmentSlots = Action("ListAppointmentSlots")
ListDatasets = Action("ListDatasets")
ListDomains = Action("ListDomains")
ListIntegrations = Action("ListIntegrations")
ListPatientAppointments = Action("ListPatientAppointments")
ListPatientInsuranceCoverages = Action("ListPatientInsuranceCoverages")
ListPatientMedications = Action("ListPatientMedications")
ListPatientPharmacyPrescriptions = Action("ListPatientPharmacyPrescriptions")
ListProviders = Action("ListProviders")
ListSessionRecords = Action("ListSessionRecords")
ListSubscriptions = Action("ListSubscriptions")
ListTagsForResource = Action("ListTagsForResource")
MatchPatient = Action("MatchPatient")
PublishAgent = Action("PublishAgent")
RescheduleAppointment = Action("RescheduleAppointment")
ResetPassword = Action("ResetPassword")
ScheduleAppointment = Action("ScheduleAppointment")
StartMedicalCodingJob = Action("StartMedicalCodingJob")
StartMedicalScribeListeningSession = Action("StartMedicalScribeListeningSession")
StartPatientInsightsJob = Action("StartPatientInsightsJob")
SubmitFeedback = Action("SubmitFeedback")
SubmitMedicationRenewal = Action("SubmitMedicationRenewal")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAgent = Action("UpdateAgent")
UpdateIntegration = Action("UpdateIntegration")
UpdateSession = Action("UpdateSession")
