"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolDisabled
    target = ToolTarget()
    mothers = (ToolStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateEvent",
        "event": "tool disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool disabled event",
        "classDescription": "class contained all basic information/functinality of a tool disabled event"
    }
