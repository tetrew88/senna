"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolLocked
    target = ToolTarget()
    mothers = (ToolStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateEvent",
        "event": "tool locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool locked event",
        "classDescription": "class contained all basic information/functinality of a tool locked event"
    }
