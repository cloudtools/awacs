# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Certificate Manager"
prefix = "acm"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AddTagsToCertificate = Action("AddTagsToCertificate")
CreateAcmeDomainValidation = Action("CreateAcmeDomainValidation")
CreateAcmeEndpoint = Action("CreateAcmeEndpoint")
CreateAcmeExternalAccountBinding = Action("CreateAcmeExternalAccountBinding")
CreateTimeStamp = Action("CreateTimeStamp")
DeleteAcmeDomainValidation = Action("DeleteAcmeDomainValidation")
DeleteAcmeEndpoint = Action("DeleteAcmeEndpoint")
DeleteAcmeExternalAccountBinding = Action("DeleteAcmeExternalAccountBinding")
DeleteCertificate = Action("DeleteCertificate")
DeleteMemberCertificate = Action("DeleteMemberCertificate")
DeleteMemberCertificateAuthority = Action("DeleteMemberCertificateAuthority")
DescribeAcmeAccount = Action("DescribeAcmeAccount")
DescribeAcmeDomainValidation = Action("DescribeAcmeDomainValidation")
DescribeAcmeEndpoint = Action("DescribeAcmeEndpoint")
DescribeAcmeExternalAccountBinding = Action("DescribeAcmeExternalAccountBinding")
DescribeCertificate = Action("DescribeCertificate")
ExportCertificate = Action("ExportCertificate")
GetAccountConfiguration = Action("GetAccountConfiguration")
GetAcmeExternalAccountBindingCredentials = Action(
    "GetAcmeExternalAccountBindingCredentials"
)
GetCertificate = Action("GetCertificate")
GetInventoryConfiguration = Action("GetInventoryConfiguration")
GetInventoryInsights = Action("GetInventoryInsights")
ImportCertificate = Action("ImportCertificate")
ListAcmeAccounts = Action("ListAcmeAccounts")
ListAcmeDomainValidations = Action("ListAcmeDomainValidations")
ListAcmeEndpoints = Action("ListAcmeEndpoints")
ListAcmeExternalAccountBindings = Action("ListAcmeExternalAccountBindings")
ListCertificateDomainValidations = Action("ListCertificateDomainValidations")
ListCertificates = Action("ListCertificates")
ListInventoryFindings = Action("ListInventoryFindings")
ListInventoryRelatedResources = Action("ListInventoryRelatedResources")
ListInventoryUsages = Action("ListInventoryUsages")
ListTagsForCertificate = Action("ListTagsForCertificate")
ListTagsForResource = Action("ListTagsForResource")
PutAccountConfiguration = Action("PutAccountConfiguration")
PutInventoryConfiguration = Action("PutInventoryConfiguration")
RemoveTagsFromCertificate = Action("RemoveTagsFromCertificate")
RenewCertificate = Action("RenewCertificate")
RenewMemberCertificate = Action("RenewMemberCertificate")
RequestCertificate = Action("RequestCertificate")
ResendValidationEmail = Action("ResendValidationEmail")
RestoreMemberCertificateAuthority = Action("RestoreMemberCertificateAuthority")
RevokeAcmeAccount = Action("RevokeAcmeAccount")
RevokeAcmeExternalAccountBinding = Action("RevokeAcmeExternalAccountBinding")
RevokeCertificate = Action("RevokeCertificate")
RevokeMemberCertificate = Action("RevokeMemberCertificate")
RevokeMemberIssuedCertificate = Action("RevokeMemberIssuedCertificate")
SearchCertificates = Action("SearchCertificates")
SearchInventory = Action("SearchInventory")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAcmeDomainValidation = Action("UpdateAcmeDomainValidation")
UpdateAcmeEndpoint = Action("UpdateAcmeEndpoint")
UpdateCertificate = Action("UpdateCertificate")
UpdateCertificateOptions = Action("UpdateCertificateOptions")
UpdateMemberCertificateAuthority = Action("UpdateMemberCertificateAuthority")
UpdateMemberCertificateOptions = Action("UpdateMemberCertificateOptions")
