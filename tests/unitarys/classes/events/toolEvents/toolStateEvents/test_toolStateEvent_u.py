"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolStateEvent
    target = ToolTarget()
    mothers = (ClassStateEvent, ToolEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "toolStateEvent",
        "event": "tool state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool state event",
        "classDescription": "class contained all basic information/functinality of a tool state event"
    }
