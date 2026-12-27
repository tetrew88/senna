"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolStateError
    target = ToolTarget()
    mothers = (ClassStateError, ToolError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "toolStateError",
        "event": "tool state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool state error",
        "classDescription": "class contained all basic information/functinality of all tool state error of the core"
    }
