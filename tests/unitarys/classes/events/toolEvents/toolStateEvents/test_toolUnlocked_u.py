"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolUnlocked
    target = ToolTarget()
    mothers = (ToolStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateEvent",
        "event": "tool unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool unlocked event",
        "classDescription": "class contained all basic information/functinality of a tool unlocked event"
    }
