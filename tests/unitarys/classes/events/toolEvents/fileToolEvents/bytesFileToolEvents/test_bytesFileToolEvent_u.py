"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.bytesFileToolEvents.bytesFileToolEvent import *
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileToolEvent
    target = ToolTarget(BytesFileTool)
    mothers = (FileToolEvent,)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "bytesFileToolEvent",
        "event": "bytes file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file tool event",
        "classDescription": "class contained all basic information/functinality of all bytes file tool event of the core"
    }
