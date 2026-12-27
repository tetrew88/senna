"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemToolEvent import *
from classes.tools.systemTools.systemTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemToolEvent
    target = ToolTarget(SystemTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "systemValue": "",
        "systemAction": "",
        "eventType": "systemToolEvent",
        "event": "system tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system tool event",
        "classDescription": "class contained all basic information/functinality of all system tool event of the core"
    }
