"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolActivated
    target = ToolTarget()
    mothers = (ToolStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateEvent",
        "event": "tool activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool activated event",
        "classDescription": "class contained all basic information/functinality of a tool activated event"
    }
