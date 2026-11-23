# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Network Flow Monitor"
prefix = "networkflowmonitor"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


CreateMonitor = Action("CreateMonitor")
CreatePerformanceMonitor = Action("CreatePerformanceMonitor")
CreateScope = Action("CreateScope")
DeleteMonitor = Action("DeleteMonitor")
DeletePerformanceMonitor = Action("DeletePerformanceMonitor")
DeleteScope = Action("DeleteScope")
GetMonitor = Action("GetMonitor")
GetMonitorScopeSuggestions = Action("GetMonitorScopeSuggestions")
GetPerformanceMonitor = Action("GetPerformanceMonitor")
GetQueryResultsMonitorTopContributors = Action("GetQueryResultsMonitorTopContributors")
GetQueryResultsPerformanceMonitor = Action("GetQueryResultsPerformanceMonitor")
GetQueryResultsWorkloadInsightsTopContributors = Action(
    "GetQueryResultsWorkloadInsightsTopContributors"
)
GetQueryResultsWorkloadInsightsTopContributorsData = Action(
    "GetQueryResultsWorkloadInsightsTopContributorsData"
)
GetQueryStatusMonitorTopContributors = Action("GetQueryStatusMonitorTopContributors")
GetQueryStatusPerformanceMonitor = Action("GetQueryStatusPerformanceMonitor")
GetQueryStatusWorkloadInsightsTopContributors = Action(
    "GetQueryStatusWorkloadInsightsTopContributors"
)
GetQueryStatusWorkloadInsightsTopContributorsData = Action(
    "GetQueryStatusWorkloadInsightsTopContributorsData"
)
GetScope = Action("GetScope")
ListMonitors = Action("ListMonitors")
ListPerformanceMonitors = Action("ListPerformanceMonitors")
ListScopes = Action("ListScopes")
ListTagsForResource = Action("ListTagsForResource")
Publish = Action("Publish")
StartQueryMonitorTopContributors = Action("StartQueryMonitorTopContributors")
StartQueryPerformanceMonitor = Action("StartQueryPerformanceMonitor")
StartQueryWorkloadInsightsTopContributors = Action(
    "StartQueryWorkloadInsightsTopContributors"
)
StartQueryWorkloadInsightsTopContributorsData = Action(
    "StartQueryWorkloadInsightsTopContributorsData"
)
StopQueryMonitorTopContributors = Action("StopQueryMonitorTopContributors")
StopQueryPerformanceMonitor = Action("StopQueryPerformanceMonitor")
StopQueryWorkloadInsightsTopContributors = Action(
    "StopQueryWorkloadInsightsTopContributors"
)
StopQueryWorkloadInsightsTopContributorsData = Action(
    "StopQueryWorkloadInsightsTopContributorsData"
)
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateMonitor = Action("UpdateMonitor")
UpdatePerformanceMonitor = Action("UpdatePerformanceMonitor")
UpdateScope = Action("UpdateScope")
