"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.fileToolEvent import *
from classes.tools.fileTools.fileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileToolEvent
    target = ToolTarget(FileTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "fileToolEvent",
        "event": "file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file tool event",
        "classDescription": "class contained all basic information/functinality of all file tool event of the core"
    }
