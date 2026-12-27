"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolActiveError
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateError",
        "event": "tool active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of tool active error",
        "classDescription": "class contained all basic information/functinality of a tool active error"
    }
