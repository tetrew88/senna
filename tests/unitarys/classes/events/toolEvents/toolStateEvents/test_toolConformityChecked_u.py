"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolConformityChecked
    target = ToolTarget()
    mothers = (ToolStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateEvent",
        "event": "tool conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool conformity checked event",
        "classDescription": "class contained all basic information/functinality of a tool conformity checked event"
    }
