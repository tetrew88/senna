"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolLockedError
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateError",
        "event": "tool locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of tool locked error",
        "classDescription": "class contained all basic information/functinality of a tool locked error"
    }
