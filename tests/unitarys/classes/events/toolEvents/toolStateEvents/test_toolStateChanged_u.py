"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolStateChanged
    target = ToolTarget()
    mothers = (ToolStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "toolStateEvent",
        "event": "tool state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool state changed event",
        "classDescription": "class contained all basic information/functinality of a tool state changed event"
    }
