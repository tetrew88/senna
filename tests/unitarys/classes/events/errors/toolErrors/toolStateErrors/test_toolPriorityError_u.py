"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolPriorityError
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "toolStateError",
        "event": "tool priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of tool priority error",
        "classDescription": "class contained all basic information/functinality of a tool priority error"
    }
