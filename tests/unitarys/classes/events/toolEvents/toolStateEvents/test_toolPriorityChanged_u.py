"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolPriorityChanged
    target = ToolTarget()
    mothers = (ToolStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "toolStateEvent",
        "event": "tool priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool priority changed event",
        "classDescription": "class contained all basic information/functinality of a tool priority changed event"
    }
