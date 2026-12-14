# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Cloud Extensions"
prefix = "cloudextensions"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


CreateProfile = Action("CreateProfile")
CreateProfileEntry = Action("CreateProfileEntry")
DeleteProfile = Action("DeleteProfile")
DeleteProfileEntry = Action("DeleteProfileEntry")
GetExtension = Action("GetExtension")
GetProfile = Action("GetProfile")
GetProfileEntry = Action("GetProfileEntry")
ListExtensionVersions = Action("ListExtensionVersions")
ListExtensions = Action("ListExtensions")
ListProfileEntries = Action("ListProfileEntries")
ListProfiles = Action("ListProfiles")
ListTagsForResource = Action("ListTagsForResource")
SyncState = Action("SyncState")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateProfile = Action("UpdateProfile")
UpdateProfileEntry = Action("UpdateProfileEntry")
