"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolExpired
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "eventType": "toolLifeCycleEvent",
        "event": "tool expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool expired event",
        "classDescription": "class contained all basic information/functinality of a tool expired event"
    }
