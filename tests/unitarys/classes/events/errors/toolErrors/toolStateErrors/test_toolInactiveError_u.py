"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolInactiveError
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateError",
        "event": "tool inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of tool inactive error",
        "classDescription": "class contained all basic information/functinality of a tool inactive error"
    }
