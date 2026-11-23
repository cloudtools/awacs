# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Kinesis Data Streams"
prefix = "kinesis"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AcknowledgeDeadLetterQueueRecords = Action("AcknowledgeDeadLetterQueueRecords")
AcknowledgeQueueRecords = Action("AcknowledgeQueueRecords")
AddTagsToStream = Action("AddTagsToStream")
AssociateStreamsWithChannel = Action("AssociateStreamsWithChannel")
AssociateStreamsWithQueue = Action("AssociateStreamsWithQueue")
CreateChannel = Action("CreateChannel")
CreateQueue = Action("CreateQueue")
CreateStream = Action("CreateStream")
DecreaseStreamRetentionPeriod = Action("DecreaseStreamRetentionPeriod")
DeleteChannel = Action("DeleteChannel")
DeleteQueue = Action("DeleteQueue")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DeleteStream = Action("DeleteStream")
DeregisterStreamConsumer = Action("DeregisterStreamConsumer")
DescribeAccountSettings = Action("DescribeAccountSettings")
DescribeChannel = Action("DescribeChannel")
DescribeLimits = Action("DescribeLimits")
DescribeQueue = Action("DescribeQueue")
DescribeStream = Action("DescribeStream")
DescribeStreamConsumer = Action("DescribeStreamConsumer")
DescribeStreamSummary = Action("DescribeStreamSummary")
DisableEnhancedMonitoring = Action("DisableEnhancedMonitoring")
EnableEnhancedMonitoring = Action("EnableEnhancedMonitoring")
GetRecords = Action("GetRecords")
GetResourcePolicy = Action("GetResourcePolicy")
GetShardIterator = Action("GetShardIterator")
IncreaseStreamRetentionPeriod = Action("IncreaseStreamRetentionPeriod")
InjectApiError = Action("InjectApiError")
ListChannels = Action("ListChannels")
ListQueues = Action("ListQueues")
ListShards = Action("ListShards")
ListStreamConsumers = Action("ListStreamConsumers")
ListStreams = Action("ListStreams")
ListTagsForResource = Action("ListTagsForResource")
ListTagsForStream = Action("ListTagsForStream")
MergeShards = Action("MergeShards")
PutRecord = Action("PutRecord")
PutRecords = Action("PutRecords")
PutResourcePolicy = Action("PutResourcePolicy")
ReceiveDeadLetterQueueRecords = Action("ReceiveDeadLetterQueueRecords")
ReceiveQueueRecords = Action("ReceiveQueueRecords")
RegisterStreamConsumer = Action("RegisterStreamConsumer")
RemoveTagsFromStream = Action("RemoveTagsFromStream")
RestoreDeadLetterQueueRecords = Action("RestoreDeadLetterQueueRecords")
SplitShard = Action("SplitShard")
StartStreamEncryption = Action("StartStreamEncryption")
StopStreamEncryption = Action("StopStreamEncryption")
SubscribeToShard = Action("SubscribeToShard")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateAccountSettings = Action("UpdateAccountSettings")
UpdateChannel = Action("UpdateChannel")
UpdateDeadLetterQueueRecordsVisibility = Action(
    "UpdateDeadLetterQueueRecordsVisibility"
)
UpdateMaxRecordSize = Action("UpdateMaxRecordSize")
UpdateQueue = Action("UpdateQueue")
UpdateQueueRecordsVisibility = Action("UpdateQueueRecordsVisibility")
UpdateShardCount = Action("UpdateShardCount")
UpdateStreamMode = Action("UpdateStreamMode")
UpdateStreamRecordDistributionStrategy = Action(
    "UpdateStreamRecordDistributionStrategy"
)
UpdateStreamWarmThroughput = Action("UpdateStreamWarmThroughput")
