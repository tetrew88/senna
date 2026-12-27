"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.processToolEvents.processToolEvent import *
from classes.tools.processTools.processTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_processToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessToolEvent
    target = ToolTarget(ProcessTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "processPid": -1,
        "processAction": "",
        "eventType": "processToolEvent",
        "event": "process tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process tool event",
        "classDescription": "class contained all basic information/functinality of all process tool event of the core"
    }
