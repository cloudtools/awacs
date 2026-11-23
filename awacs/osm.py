# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon OpenSearch Memory"
prefix = "osm"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


BatchGetEvent = Action("BatchGetEvent")
CreateEvent = Action("CreateEvent")
CreateMemory = Action("CreateMemory")
CreateSpace = Action("CreateSpace")
DeleteEvent = Action("DeleteEvent")
DeleteMemory = Action("DeleteMemory")
DeleteSpace = Action("DeleteSpace")
GetEvent = Action("GetEvent")
GetMemory = Action("GetMemory")
GetSpace = Action("GetSpace")
ListEvents = Action("ListEvents")
ListMemories = Action("ListMemories")
ListSpaces = Action("ListSpaces")
ListTagsForResource = Action("ListTagsForResource")
SearchEvents = Action("SearchEvents")
SearchMemories = Action("SearchMemories")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateMemory = Action("UpdateMemory")
UpdateSpace = Action("UpdateSpace")
