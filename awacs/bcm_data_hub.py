# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "AWS Billing and Cost Management Data Hub"
prefix = "bcm-data-hub"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


CancelQueryExecution = Action("CancelQueryExecution")
CreateDataset = Action("CreateDataset")
DeleteDataset = Action("DeleteDataset")
GetDataset = Action("GetDataset")
GetDatasetSchema = Action("GetDatasetSchema")
GetQueryExecution = Action("GetQueryExecution")
GetQueryExecutionResults = Action("GetQueryExecutionResults")
ListDatasets = Action("ListDatasets")
ListQueryExecutions = Action("ListQueryExecutions")
ListTagsForResource = Action("ListTagsForResource")
StartQueryExecution = Action("StartQueryExecution")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateDataset = Action("UpdateDataset")
