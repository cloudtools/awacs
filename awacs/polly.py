# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon Polly"
prefix = "polly"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


CreateVoice = Action("CreateVoice")
DeleteLexicon = Action("DeleteLexicon")
DeleteVoice = Action("DeleteVoice")
DescribeVoices = Action("DescribeVoices")
GetLexicon = Action("GetLexicon")
GetSpeechSynthesisTask = Action("GetSpeechSynthesisTask")
GetVoice = Action("GetVoice")
ListLexicons = Action("ListLexicons")
ListSpeechSynthesisTasks = Action("ListSpeechSynthesisTasks")
ListTagsForResource = Action("ListTagsForResource")
PutLexicon = Action("PutLexicon")
StartSpeechSynthesisStream = Action("StartSpeechSynthesisStream")
StartSpeechSynthesisTask = Action("StartSpeechSynthesisTask")
SynthesizeSpeech = Action("SynthesizeSpeech")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
