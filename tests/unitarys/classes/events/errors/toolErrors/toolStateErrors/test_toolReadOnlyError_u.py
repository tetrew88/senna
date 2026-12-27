"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolReadOnlyError
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateError",
        "event": "tool read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of tool read only error",
        "classDescription": "class contained all basic information/functinality of a tool read only error"
    }
