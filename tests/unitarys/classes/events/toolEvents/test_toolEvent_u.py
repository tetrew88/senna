"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolEvent
    target = ToolTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "toolEvent",
        "event": "tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool event",
        "classDescription": "class contained all basic information/functinality of all tool event of the core"
    }
