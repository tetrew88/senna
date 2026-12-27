"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.jsonFileToolEvents.jsonFileToolEvent import *
from classes.tools.fileTools.jsonFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileToolEvent
    target = ToolTarget(JsonFileTool)
    mothers = (FileToolEvent,)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "jsonFileToolEvent",
        "event": "json file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file tool event",
        "classDescription": "class contained all basic information/functinality of all json file tool event of the core"
    }
