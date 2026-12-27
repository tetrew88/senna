"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.timeToolEvents.timeToolEvent import *
from classes.tools.timeTools.timeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_timeToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimeToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimeToolEvent
    target = ToolTarget(TimeTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "timeValue": "",
        "timeAction": "",
        "eventType": "timeToolEvent",
        "event": "time tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of time tool event",
        "classDescription": "class contained all basic information/functinality of all time tool event of the core"
    }
