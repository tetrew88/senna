"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.folderToolEvents.folderToolEvent import *
from classes.tools.folderTools.folderTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderToolEvent
    target = ToolTarget(FolderTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "folderPath": "",
        "folderAction": "",
        "eventType": "folderToolEvent",
        "event": "folder tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder tool event",
        "classDescription": "class contained all basic information/functinality of all folder tool event of the core"
    }
